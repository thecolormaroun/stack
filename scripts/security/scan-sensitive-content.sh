#!/usr/bin/env bash
set -euo pipefail

# Scan the prospective checkout in one pass. Only paths, line numbers and
# rule names are printed, including when the scan detects a secret.
python3 - <<'PY'
import os
from pathlib import Path
import re
import subprocess
import sys

root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
files = subprocess.check_output(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=root)
excluded = {".gitleaks.toml", "scripts/security/scan-sensitive-content.sh"}
always = [
    (r"-----BEGIN[ A-Z0-9]+PRIVATE\s+KEY-----", "private key material"),
    (r"https?://[^\s/:@]+:[^\s@]+@", "URL contains embedded credentials"),
    (r"/Users/m[a]roun/", "local Maroun machine path"),
    (r"(?i)\.codex/(?:sessions|archived_sessions|memories)|rollout-\d{4}-\d{2}-\d{2}T[\d-]+-[a-f0-9-]+\.jsonl",
     "private Codex session or memory artifact"),
    (r"(?i)finance/amazon|amazon-collette|account_snapshots|monarch|copilot[\s_-]*account",
     "personal finance or household account lane"),
]
secret = [
    (r"sk-ant-api03-[\w-]{20,}|sk-proj-[\w-]{20,}|sk-[\w-]{32,}|gh[pousr]_[A-Za-z0-9_]{32,}|"
     r"github_pat_[A-Za-z0-9_]{32,}|AKIA[A-Z0-9]{16}|AIza[\w-]{35}|xox[baprs]-[\w-]{20,}",
     "provider token pattern"),
    (r"(?i)(?:api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|password|private[_-]?key)"
     r"\s*[:=]\s*[\"']?[a-z0-9_./+=-]{16,}", "secret-looking config assignment"),
]
placeholder = re.compile(r"\$\{\{[^}]*secrets\.[^}]*}}|<your_|<example|example_|changeme|replace_me|"
                         r"not-a-real|redacted|placeholder", re.I)
always = [(re.compile(pattern), label) for pattern, label in always]
secret = [(re.compile(pattern), label) for pattern, label in secret]
failures = 0


def report(rel, line, label):
    global failures
    failures += 1
    print(f"{rel}:{line}: sensitive-content: {label}", file=sys.stderr)


for raw in sorted(set(files.split(b"\0")) - {b""}):
    rel = os.fsdecode(raw)
    if rel in excluded or rel.startswith((".git/", "node_modules/")):
        continue
    path = root / rel
    if not path.is_file() and not path.is_symlink():
        continue
    name = path.name.lower()
    if path.suffix.lower() in {".pem", ".p12", ".pfx", ".key", ".asc", ".kdbx", ".mobileconfig"}:
        report(rel, 0, "private key, certificate, or credential-like file extension")
    if (name == ".env" or name.startswith(".env.") or name.endswith(".env")) and not name.endswith(
        (".example", ".sample", ".template")
    ):
        report(rel, 0, "environment file should not be committed")
    if (name.endswith(".local.json") or ".secrets." in name
            or name.endswith(".json") and ("secret" in name or "credentials" in name)):
        report(rel, 0, "local settings or credential-like file name")
    if path.is_symlink():
        data = os.fsencode(os.readlink(path))
    else:
        data = path.read_bytes()
    if b"\0" in data:
        continue
    for index, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
        for pattern, label in always:
            if pattern.search(line):
                report(rel, index, label)
        if not placeholder.search(line):
            for pattern, label in secret:
                if pattern.search(line):
                    report(rel, index, label)

if failures:
    print(f"\nStack sensitive content scan failed with {failures} finding(s).", file=sys.stderr)
    print("Review the flagged lines without pasting secret values into chat or PR comments.", file=sys.stderr)
    sys.exit(1)
print("Stack sensitive content scan passed.")
PY
