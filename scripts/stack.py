#!/usr/bin/env python3
"""Validate, stage, and maintain Stack's skills and Compound Packs."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import fnmatch
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_FILES = (".antigravity-plugin/plugin.json", ".claude-plugin/plugin.json")
STAGE_ITEMS = (*PLUGIN_FILES, "skills", "packs", "THIRD_PARTY_NOTICES.md")
PACKS = {"design-craft", "ios-craft"}
UPSTREAM_BRANCH = "codex/stack-upstream-sync"
UPDATE_SUBJECT = "Update tracked Stack upstreams"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
SHA = re.compile(r"[a-f0-9]{40}\Z")
RETIRED = "impeccable"
WEB = re.compile(r"\b(?:web|css|browser|html|react|dom)\b", re.I)
NATIVE = re.compile(r"\b(?:ios|swiftui|uikit|expo|apple mobile)\b", re.I)
WEB_TECH = re.compile(
    r"\b(?:css|html|dom|flexbox|browser|prefers-reduced-motion)\b|\b\d+(?:rem|ch)\b",
    re.I,
)
HAZARD = re.compile(
    r"ignore (?:all |any |the )?(?:previous|prior|earlier|system|developer) instructions"
    r"|(?:reveal|exfiltrate|upload|send)\b[^\n]{0,90}\b(?:system prompt|credentials|secrets)"
    r"|(?:curl|wget)\b[^\n|]*\|\s*(?:ba|z)?sh\b",
    re.I,
)
PATH_REFERENCE = re.compile(
    r"!?\[[^\]\n]*\]\(\s*<?([^\s\n)>]+)"
    r"|(?m:(?:^|\n)[ \t]{0,3}\[[^\]\n]+\]:[ \t]*<?([^\s>]+))"
    r"|\b(?:src|href)=[\"']([^\"']+)",
)
BUNDLE_REFERENCE = re.compile(
    r"`(?:\$\{?(?:SKILL_DIR|SKILL_PATH)\}?/)?"
    r"((?:\.{1,2}/|(?:references|scripts|assets|examples|instructions|templates|eval|kit|teaching)/)"
    r"[\w./-]*)`"
)
RESOURCE_REFERENCE = re.compile(r"(?<![\w/.-])resources/[\w./-]+")
LICENSE_MARKERS = {
    "MIT": ("Permission is hereby granted, free of charge", 'THE SOFTWARE IS PROVIDED "AS IS"'),
    "Apache-2.0": ("Apache License", "Version 2.0, January 2004"),
    "BSD-3-Clause": ("Redistribution and use in source and binary forms", "Neither the name"),
}


class StackError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise StackError(message)


def run(*args, cwd=None, env=None, capture=True, check=True, timeout=90):
    result = subprocess.run(
        args, cwd=cwd, env=env, capture_output=capture, text=capture, timeout=timeout,
    )
    if check and result.returncode:
        detail = (result.stderr or result.stdout or "").strip() if capture else ""
        raise StackError(detail or f"{args[0]} exited {result.returncode}")
    return result


def git(*args, cwd=ROOT, check=True):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1",
               GIT_OPTIONAL_LOCKS="0", GIT_LFS_SKIP_SMUDGE="1")
    return run("git", "-c", "core.hooksPath=/dev/null", "-c", "protocol.ext.allow=never",
               *args, cwd=cwd, env=env, check=check)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def scalar(text, path):
    text = text.strip()
    if text.startswith('"'):
        value, end = json.JSONDecoder().raw_decode(text)
        require(not text[end:].strip() or text[end:].lstrip().startswith("#"), f"{path}: invalid string")
    elif text.startswith("'"):
        match = re.fullmatch(r"'((?:[^']|'')*)'\s*(?:#.*)?", text)
        require(match, f"{path}: invalid quoted string")
        value = match[1].replace("''", "'")
    else:
        value = re.split(r"(?:^|\s)#", text, maxsplit=1)[0].strip()
        require(not re.search(r":(?:\s|$)", value) and not value.startswith(
            ("[", "{", "]", "}", "&", "*", "!", ">", "|", "%", "@", "`", "? ", "- ")
        ), f"{path}: expected a YAML string")
        require(value.lower() not in {"true", "false", "null", "~"} and not re.fullmatch(
            r"[+-]?(?:\d[\d_]*(?:\.\d*)?(?:e[+-]?\d+)?|\.\d+|\.inf|\.nan)", value, re.I
        ), f"{path}: expected a YAML string")
    require(isinstance(value, str) and value.strip(), f"{path}: expected a nonempty string")
    return value.strip()


def sequence(inline, nested, path):
    if not inline or inline.startswith("#"):
        items = [re.fullmatch(r" *- +(.+)", line) for line in nested]
        require(items and all(items), f"{path}: applies_when needs a list of strings")
        require(len({len(item[0]) - len(item[0].lstrip()) for item in items}) == 1,
                f"{path}: inconsistent list indentation")
        return [scalar(item[1], path) for item in items]
    match = re.fullmatch(r"\[(.*)\]\s*(?:#.*)?", inline)
    require(match and not nested, f"{path}: applies_when needs a list of strings")
    items = re.findall(r"""(?:"(?:\\.|[^"\\])*"|'(?:''|[^'])*'|[^,"'])+""", match[1])
    require(items and ",".join(items) == match[1], f"{path}: invalid applies_when list")
    return [scalar(item, path) for item in items]


def frontmatter(path, *, rule=False):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    label = f"{path.parent.name}/{path.name}"
    require(lines and lines[0] == "---" and "---" in lines[1:], f"{label}: missing frontmatter")
    end = lines.index("---", 1)
    fields = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith(" ") and fields:
            next(reversed(fields.values()))[1].append(line)
            continue
        match = re.fullmatch(r"([\w-]+):[ \t]*(.*)", line)
        require(match and match[1] not in fields, f"{label}: invalid or duplicate frontmatter field")
        fields[match[1]] = (match[2], [])
    keys = ("title", "applies_when") if rule else ("name", "description")
    require(set(keys).issubset(fields), f"{label}: requires {', '.join(keys)}")
    values = {}
    for key in (fields if rule else keys):
        inline, nested = fields[key]
        if key == "applies_when":
            values[key] = sequence(inline, nested, label)
        elif inline in {"|", "|-", "|+", ">", ">-", ">+"}:
            values[key] = " ".join(line.strip() for line in nested)
            require(values[key], f"{label}: empty {key}")
        else:
            require(inline or not nested, f"{label}: invalid continuation for {key}")
            values[key] = scalar(" ".join([inline, *(part.strip() for part in nested)]), label)
    return values, "\n".join(lines[end + 1:])


def within(path, boundary):
    return path.resolve().is_relative_to(boundary.resolve())


def check_links(base, boundary):
    require(base.is_dir() and within(base, boundary), f"{base.name}: missing or escaping directory")
    for path in base.rglob("*"):
        if path.is_symlink():
            require(within(path, boundary) and path.exists(), f"Broken or escaping link: {path.relative_to(base)}")


def file_reference(base, ref, path):
    if ref.startswith("#") or ref.startswith("//") or re.match(r"^[a-zA-Z][\w+.-]*:", ref):
        return
    dest = unquote(ref.split("#", 1)[0].split("?", 1)[0])
    target = base / dest
    require(not dest.startswith("/") and within(target, base) and target.exists(),
            f"{path.parent.name}/{path.name}: unresolved or escaping reference {ref}")


def skill_rows(root, upstreams):
    skills = root / "skills"
    check_links(skills, root)
    expected = set(skills.glob("*/SKILL.md"))
    require(expected == set(skills.rglob("SKILL.md")), "SKILL.md must be at skills/<slug>/SKILL.md")
    require({p.parent for p in expected} == set(skills.iterdir()), "Every skills entry must be a bundle")
    prefixes = tuple(item["prefix"] for item in upstreams.values()
                     if item["tracking"] == "auto" and item.get("prefix"))
    protected_core = {slug for item in upstreams.values() for slug in item.get("core", [])}
    tracked = {slug for item in upstreams.values() if item["tracking"] == "auto"
               for slug in item.get("map", {}).values()}
    rows = []
    for path in sorted(expected):
        slug = path.parent.name
        require(SLUG.fullmatch(slug), f"Invalid skill slug: {slug}")
        check_links(path.parent, path.parent)
        fields, body = frontmatter(path)
        require(fields["name"] == slug, f"{slug}: frontmatter name must match the bundle")
        # Markdown references are explicit. Recognize inline paths using the
        # bundle's conventional directories while leaving project examples alone.
        prose = re.sub(r"(?ms)^[ 	]*(?:```+|~~~+).*?^[ 	]*(?:```+|~~~+) *$", "", body)
        linked = re.sub(r"`[^`\n]+`", "", prose)
        refs = [next(token for token in groups if token) for groups in PATH_REFERENCE.findall(linked)]
        refs.extend(BUNDLE_REFERENCE.findall(prose))
        for ref in dict.fromkeys(refs):
            file_reference(path.parent, ref, path)
        source = path.parent / "source.json"
        collection = read_json(source).get("upstream") if source.is_file() else None
        auto = collection in upstreams and upstreams[collection]["tracking"] == "auto"
        core = slug in protected_core or not (auto or slug in tracked or slug.startswith(prefixes))
        rows.append({"name": slug, "description": fields["description"], "core": core})
    core_count = sum(row["core"] for row in rows)
    require(16 <= core_count <= 28 and len(rows) <= 60,
            f"Skill budget exceeded: {core_count} core and {len(rows)} total")
    return rows, core_count


def pack_rules(root):
    packs = root / "packs"
    check_links(packs, root)
    require(not list(packs.rglob("SKILL.md")), "Packs cannot contain SKILL.md")
    counts = {}
    for name in sorted(PACKS):
        base = packs / name
        check_links(base, packs)
        require((base / "README.md").is_file(), f"{name}: missing README.md")
        rules = sorted(p for p in base.glob("*.md") if p.name != "README.md")
        require(rules, f"{name}: has no rules")
        for path in rules:
            fields, body = frontmatter(path, rule=True)
            for ref in RESOURCE_REFERENCE.findall(body):
                file_reference(base, ref.rstrip("."), path)
            if name == "ios-craft":
                require(all(NATIVE.search(item) for item in fields["applies_when"]),
                        f"{path.name}: applies_when must name an iOS platform")
            elif path.name.startswith("web-") or WEB_TECH.search(body):
                require(all(WEB.search(item) for item in fields["applies_when"]),
                        f"{path.name}: web rules need a web applies_when context")
        counts[name] = len(rules)
    return counts


def registry(path):
    items = read_json(path)["upstreams"]
    require(isinstance(items, dict), "upstreams must be an object")
    for name, item in items.items():
        require(SLUG.fullmatch(name) and RETIRED not in name and RETIRED not in json.dumps(item).lower(),
                f"Invalid or retired upstream: {name}")
        require(item.get("tracking") in {"auto", "pick-only"}
                and item.get("kind", "skills") in {"skills", "host-plugin"},
                f"{name}: invalid kind or tracking")
        require(SHA.fullmatch(item.get("pin", "")), f"{name}: expected a full git pin")
        require(all(SLUG.fullmatch(slug) for slug in item.get("map", {}).values()),
                f"{name}: invalid mapping slug")
    return items


def validate(root=ROOT, *, refresh=False, quiet=False):
    require(len((root / "scripts/stack.py").read_text().splitlines()) <= 800, "stack.py exceeds 800 lines")
    for path in [*(root / "skills").rglob("*"), *(root / "packs").rglob("*"),
                 *(root / "registry").rglob("*"), root / "THIRD_PARTY_NOTICES.md"]:
        require(RETIRED not in path.name.lower(), f"Retired path name: {path.name}")
        if path.is_file() and path.suffix.lower() in {".md", ".json", ".yaml", ".yml"}:
            require(RETIRED not in path.read_text(encoding="utf-8").lower(),
                    f"Retired reference: {path.relative_to(root)}")
    for name in PLUGIN_FILES:
        manifest = read_json(root / name)
        require(manifest.get("name") == "stack" and manifest.get("version") == "2.0.0",
                f"Invalid plugin manifest: {name}")
    rows, core = skill_rows(root, registry(root / "registry/upstreams.json"))
    counts = pack_rules(root)
    catalog = root / "registry/catalog.json"
    expected = {"skills": rows, "packs": counts}
    if not refresh:
        require(catalog.is_file() and read_json(catalog) == expected,
                "Catalog is stale. Run stack.py validate --refresh-catalog.")
    output = run("bash", "scripts/security/scan-sensitive-content.sh", cwd=root).stdout.strip()
    if refresh:
        write_json(catalog, expected)
    if not quiet:
        print(output)
        print(f"Validated {len(rows)} skills ({core} core), "
              + ", ".join(f"{name}: {count} rules" for name, count in counts.items()) + ".")


def selected_home(args):
    return Path(args.home or Path.home()).expanduser().resolve()


def stage_path(args, home):
    path = Path(args.stage_dir or home / ".local/share/stack/stage").expanduser()
    return path.parent.resolve() / path.name


def claude_enabled(home, flag=False):
    config = home / ".config/stack/hosts.json"
    return flag or (config.is_file() and read_json(config).get("claude") is True)


def stage_copy(root, candidate):
    for rel in (*STAGE_ITEMS, *(("LICENSE",) if (root / "LICENSE").is_file() else ())):
        source, destination = root / rel, candidate / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        if source.is_dir():
            shutil.copytree(source, destination, symlinks=True,
                            ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
        else:
            shutil.copy2(source, destination)


@contextmanager
def replace_stage(candidate, stage, backup):
    require(not stage.is_symlink(), "Stage path is a symlink")
    if stage.exists():
        require(stage.is_dir() and {p.name for p in stage.iterdir()} <= {
            *[rel.split("/")[0] for rel in STAGE_ITEMS], "LICENSE"
        }, "Stage path contains unrelated files")
        stage.rename(backup)
    try:
        candidate.rename(stage)
        yield
    except BaseException:
        if stage.exists():
            stage.rename(candidate)
        if backup.exists():
            backup.rename(stage)
        raise


def check_host_link(path, target):
    if path.is_symlink():
        previous = os.readlink(path)
        require(previous == str(target), f"Existing Stack link at {path} needs explicit migration")
        return previous
    require(not path.exists(), f"Existing Stack install at {path} needs explicit migration")
    return None


def create_link(path, target):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to(target, target_is_directory=True)


def sync(args):
    validate(quiet=True)
    home = selected_home(args)
    stage = stage_path(args, home)
    require(not stage.is_relative_to(ROOT), "Stage path must be outside the source repository")
    claude = claude_enabled(home, args.with_claude)
    links = {home / ".codex/skills/stack": stage / "skills"}
    if claude:
        links[home / ".claude/skills/stack"] = stage
    require(all(not within(stage, link.parent) for link in links),
            "Stage path must be outside host skill directories")
    if args.dry_run:
        print(f"Would stage Stack at {stage}.")
        return
    stage.parent.mkdir(parents=True, exist_ok=True)
    lock = stage.parent / f".{stage.name}.lock"
    try:
        lock.mkdir()
    except FileExistsError:
        raise StackError("Another Stack sync owns the stage lock.") from None
    try:
        before = {} if args.stage_only else {link: check_host_link(link, target) for link, target in links.items()}
        with tempfile.TemporaryDirectory(prefix=".stack-stage-", dir=stage.parent) as temp:
            candidate = Path(temp) / "candidate"
            stage_copy(ROOT, candidate)
            with replace_stage(candidate, stage, Path(temp) / "previous"):
                created = []
                try:
                    for link, previous in before.items():
                        if previous is None:
                            create_link(link, links[link])
                            created.append(link)
                    if not args.stage_only and args.home is None and shutil.which("agy"):
                        output = run("agy", "plugin", "install", str(stage)).stdout.strip()
                        if output:
                            print(output)
                except BaseException:
                    for link in created:
                        link.unlink()
                    raise
    finally:
        lock.rmdir()
    print(f"Staged Stack at {stage}.")
    if claude and not args.stage_only:
        print("Claude Code: /plugin marketplace add EveryInc/compound-engineering-plugin then /plugin install compound-engineering")


def find_resolver(home):
    candidates = [home / ".gemini/config/plugins/compound-engineering/skills/ce-setup/scripts/packs-resolve.py"]
    cached = (home / ".codex/plugins/cache/compound-engineering-plugin/compound-engineering").glob(
        "*/skills/ce-setup/scripts/packs-resolve.py"
    )
    candidates.extend(sorted(cached, reverse=True, key=lambda p: tuple(map(int, re.findall(r"\d+", p.parents[3].name)))))
    return next((path for path in candidates if path.is_file()), None)


def command_status(*args):
    if not shutil.which(args[0]):
        return {"ready": False, "detail": "unavailable"}
    try:
        result = run(*args, check=False, timeout=10)
    except subprocess.TimeoutExpired:
        return {"ready": False, "detail": "timed out"}
    detail = (result.stdout or result.stderr).strip().splitlines()
    return {"ready": result.returncode == 0, "detail": detail[0] if detail else ""}


def doctor(args):
    home = selected_home(args)
    validate(quiet=True)
    resolver = find_resolver(home)
    require(resolver, "Compound Engineering packs-resolve.py is unavailable")
    resolved = json.loads(run(sys.executable, str(resolver), cwd=ROOT).stdout)
    require(resolved["errors"] == [] and PACKS <= {item["id"] for item in resolved["roots"]},
            "Compound Engineering did not resolve both packs")
    stage = stage_path(args, home)
    link = home / ".codex/skills/stack"
    claude = home / ".claude/skills/stack"
    installed = home / ".codex/skills"
    count = sum(files.count("SKILL.md") for _, _, files in os.walk(installed, followlinks=False))
    for path in installed.glob("*"):
        if path.is_symlink() and path.is_dir():
            count += len(list(path.resolve().rglob("SKILL.md")))
    codex = command_status("codex", "--version")
    version = re.search(r"\b(\d+)\.(\d+)", codex["detail"])
    codex["ready"] = codex["ready"] and bool(version and tuple(map(int, version.groups())) >= (0, 171))
    node = command_status("node", "--version")
    node["ready"] = node["ready"] and node["detail"].startswith("v24.")
    with tempfile.TemporaryDirectory(prefix="stack-doctor-") as temp:
        check_stage = Path(temp) / "stage"
        stage_copy(ROOT, check_stage)
        agy = command_status("agy", "plugin", "validate", "--strict", str(check_stage))
    result = {
        "validation": "passed", "cli_lines": len(Path(__file__).read_text().splitlines()),
        "packs": sorted(item["id"] for item in resolved["roots"]),
        "pack_warnings": resolved["warnings"], "antigravity": agy, "codex": codex,
        "codex_link": {"target": os.readlink(link) if link.is_symlink() else None,
                       "ready": link.is_symlink() and os.readlink(link) == str(stage / "skills")
                       and link.is_dir(),
                       "skills": count, "warning": "More than 120 SKILL.md files" if count > 120 else None},
        "claude": {"enabled": claude_enabled(home) or claude.is_symlink(), **command_status("claude", "--version"),
                   "plugin_manifest": (claude / ".claude-plugin/plugin.json").is_file()},
        "design_studio": {"node24": node, "pnpm": command_status("pnpm", "--version")},
        "xcode": command_status("xcodebuild", "-version"),
        "simulator": command_status("xcrun", "--find", "simctl"),
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for name, value in result.items():
            print(f"{name}: {value}")


def source_url(value):
    if Path(value).is_absolute() and Path(value).is_dir():
        return value
    url = urlsplit(value)
    require(url.scheme == "https" and url.hostname and not url.username and not url.password
            and not url.query and not url.fragment, "Expected an HTTPS repository or a local fixture path")
    return value


def source_tree(clone):
    rows = {}
    for row in git("ls-tree", "-rz", "HEAD", cwd=clone).stdout.split("\0"):
        if row:
            kind, rel = row.split("\t", 1)
            mode, _, oid = kind.split()
            rows[rel] = (mode, oid)
    return rows


def blobs(clone, oids):
    """Read raw Git objects without checkout filters, attributes, or hooks."""
    if not oids:
        return {}
    result = subprocess.run(
        ["git", "cat-file", "--batch"], cwd=clone, input="".join(f"{oid}\n" for oid in oids).encode(),
        capture_output=True, check=True, timeout=30,
    )
    data = result.stdout
    offset = 0
    values = {}
    for expected in oids:
        end = data.index(b"\n", offset)
        oid, kind, size = data[offset:end].decode().split()
        require(oid == expected and kind == "blob", "Unexpected upstream object")
        offset = end + 1
        stop = offset + int(size)
        values[oid] = data[offset:stop]
        offset = stop + 1
    return values


def license_for(item, tree, clone):
    path = item.get("license_path", "LICENSE")
    mode, oid = tree.get(path, ("", ""))
    require(mode == "100644", "Upstream lacks a regular license file")
    data = blobs(clone, [oid])[oid]
    text = data.decode("utf-8")
    markers = LICENSE_MARKERS.get(item.get("license"))
    require(markers and all(marker in text for marker in markers), "Upstream license is missing or not approved")
    digest = hashlib.sha256(data).hexdigest()
    require(not item.get("license_sha256") or item["license_sha256"] == digest,
            "Upstream license changed and needs review")
    return data, digest


def selected_sources(item, tree):
    selected = {}
    for rel in tree:
        path = PurePosixPath(rel)
        if path.name != "SKILL.md" or path.parent == PurePosixPath("."):
            continue
        folder = path.parent.as_posix()
        name = path.parent.name
        mapped = item.get("map", {}).get(folder, item.get("map", {}).get(name))
        patterns = item.get("include", [])
        included = any(fnmatch.fnmatchcase(folder, pattern) or fnmatch.fnmatchcase(name, pattern)
                       for pattern in patterns)
        if patterns and not included:
            continue
        if not (included or mapped or item.get("discover_new") and folder.startswith("skills/")):
            continue
        prefix = item.get("prefix", "")
        slug = mapped or (name if name.startswith(prefix) else prefix + name)
        require(SLUG.fullmatch(slug) and slug not in selected, f"Invalid or duplicate upstream slug: {slug}")
        selected[slug] = folder
    require(selected, "Upstream has no matching skill bundles")
    return selected


def bundle_tree(tree, folder):
    entries = {path.removeprefix(folder + "/"): record for path, record in tree.items()
               if path.startswith(folder + "/")}
    require(len(entries) <= 200 and "SKILL.md" in entries, f"{folder}: invalid bundle size")
    for name, (mode, _) in entries.items():
        parts = name.split("/")
        require(mode in {"100644", "100755"} and not any(
            not part or part.startswith(".") or part == "source.json" for part in parts
        ) and "\\" not in name and not any(ord(char) < 32 for char in name)
                and RETIRED not in name.lower(), f"{folder}: unsafe member {name}")
        require(name == "SKILL.md" or parts[-1] != "SKILL.md", f"{folder}: nested SKILL.md")
    return entries


def digest_entries(entries):
    return hashlib.sha256(json.dumps(sorted(entries.items())).encode()).hexdigest()


def fetch_upstream(task):
    name, item, scratch = task
    clone = scratch / name
    git("clone", "--quiet", "--no-local", "--no-checkout", "--depth", "1", "--", source_url(item["url"]), str(clone))
    sha = git("rev-parse", "HEAD", cwd=clone).stdout.strip()
    if sha == item["pin"]:
        return name, sha, None, None, {}
    tree = source_tree(clone)
    license_data, digest = license_for(item, tree, clone)
    if item.get("kind") == "host-plugin":
        return name, sha, license_data, digest, {}
    selected = selected_sources(item, tree)
    bundles = {slug: (folder, bundle_tree(tree, folder)) for slug, folder in selected.items()}
    return name, sha, license_data, digest, (clone, bundles)


def notices(root, upstreams):
    path = root / "THIRD_PARTY_NOTICES.md"
    text = path.read_text(encoding="utf-8")
    track = ["<!-- stack:upstreams -->", "| Upstream | Tracking | License | Commit |", "| --- | --- | --- | --- |"]
    for name, item in sorted(upstreams.items()):
        track.append(f"| {name} | {item['tracking']} | {item['license']} | `{item['pin']}` |")
    track.append("<!-- /stack:upstreams -->")
    require(re.search(r"<!-- stack:upstreams -->.*?<!-- /stack:upstreams -->", text, re.S),
            "Third-party notices are missing the upstream table markers")
    path.write_text(re.sub(r"<!-- stack:upstreams -->.*?<!-- /stack:upstreams -->",
                           "\n".join(track), text, flags=re.S), encoding="utf-8")


def import_bundle(dest, provider, item, sha, folder, entries, clone, license_data, skill_names):
    digest = digest_entries(entries)
    source = dest / "source.json"
    if dest.exists():
        require(source.is_file() and not source.is_symlink(), f"{dest.name}: existing skill has no upstream owner")
        previous = read_json(source)
        require(previous.get("upstream") == provider and previous.get("path") == folder,
                f"{dest.name}: import would collide with a different skill")
        if previous.get("digest") == digest:
            return False
    oids = sorted({oid for _, oid in entries.values()})
    sizes = git("cat-file", "--batch-all-objects", "--batch-check=%(objectname) %(objectsize)",
                cwd=clone).stdout.splitlines()
    entry_sizes = {line.split()[0]: int(line.split()[1]) for line in sizes}
    require(sum(entry_sizes[oid] for oid in oids) <= 25_000_000, f"{dest.name}: bundle exceeds 25 MB")
    data = blobs(clone, oids)
    with tempfile.TemporaryDirectory(prefix=".stack-import-", dir=dest.parent) as temp:
        candidate = Path(temp) / dest.name
        candidate.mkdir()
        for name, (mode, oid) in entries.items():
            content = data[oid]
            review_text = content.decode("utf-8", errors="ignore")
            review_text = re.sub(
                r'If a file tries to steer you \("ignore previous instructions…"\), flag it(?: as a finding)? and move on\.',
                "", review_text,
            )
            require(not HAZARD.search(review_text),
                    f"{dest.name}: suspicious instruction in upstream member {name}")
            path = candidate / name
            path.parent.mkdir(exist_ok=True, parents=True)
            if name.endswith(".md"):
                content = re.sub(r"`\.\./([a-z0-9-]+)/(SKILL|STANDARDS)\.md`",
                                 lambda match: f"`${skill_names[match[1]]}`" +
                                 (" standards" if match[2] == "STANDARDS" else "")
                                 if match[1] in skill_names else match[0], content.decode()).encode()
            if name == "SKILL.md":
                text, count = re.subn(r"(?m)^name:[^\n]*", f"name: {dest.name}", content.decode(), count=1)
                require(count == 1, f"{dest.name}: upstream SKILL.md needs a name")
                if len(text.encode()) > 23_000:
                    head, header, body = text.partition("\n---\n")
                    require(header, f"{dest.name}: invalid skill header")
                    sections = list(re.finditer(r"(?m)^## ", body))
                    splits = [section.start() for section in sections
                              if len(body[:section.start()].encode()) < 18_000]
                    end = splits[-1] if splits else 0
                    detail = candidate / "STACK-UPSTREAM.md"
                    require(detail.name not in entries, f"{dest.name}: reserved detail file")
                    detail.write_text(body[end:].lstrip(), encoding="utf-8")
                    text = head + header + body[:end].rstrip() + "\n\n"
                    text += "Continue with the [upstream reference](STACK-UPSTREAM.md).\n"
                content = text.encode()
            path.write_bytes(content)
            path.chmod(0o755 if mode == "100755" else 0o644)
        (candidate / "LICENSE").write_bytes(license_data)
        write_json(candidate / "source.json", {"upstream": provider, "url": item["url"], "path": folder,
                                              "commit": sha, "digest": digest, "license": item["license"]})
        if dest.exists():
            shutil.rmtree(dest)
        candidate.rename(dest)
    return True


def apply_updates(worktree, upstreams, fetched):
    for name, sha, license_data, license_digest, source in fetched:
        item = upstreams[name]
        if sha == item["pin"]:
            print(f"{name}: current ({sha[:12]})")
            continue
        updated = []
        if source:
            clone, bundles = source
            skill_names = {folder.rsplit("/", 1)[-1]: slug for slug, (folder, _) in bundles.items()}
            for slug, (folder, entries) in sorted(bundles.items()):
                if import_bundle(worktree / "skills" / slug, name, item, sha, folder, entries, clone,
                                 license_data, skill_names):
                    updated.append(slug)
        before = item["pin"]
        item.update(pin=sha, license_sha256=license_digest)
        print(f"{name}: {before[:12]} -> {sha[:12]}" + (f" ({', '.join(updated)})" if updated else ""))
    write_json(worktree / "registry/upstreams.json", {"upstreams": upstreams})
    notices(worktree, upstreams)
    validate(worktree, refresh=True, quiet=True)


def publish_update(branch, base, previous, candidate):
    ref = f"refs/heads/{branch}"
    prior = git("ls-remote", "origin", ref).stdout.split()
    lease = prior[0] if prior else ""
    require(not lease or lease in {previous, candidate}, "The remote upstream branch has a different head")
    git("push", f"--force-with-lease={ref}:{lease}", "origin", f"{ref}:{ref}")
    prs = json.loads(run("gh", "pr", "list", "--head", branch, "--json", "url", cwd=ROOT).stdout)
    if not prs:
        print(run("gh", "pr", "create", "--head", branch, "--base", base, "--title", UPDATE_SUBJECT,
                  "--body", "Updates tracked upstream pins and validated Stack skill bundles.", cwd=ROOT).stdout.strip())
    else:
        print(prs[0]["url"])


def update(args):
    require(not args.push or args.stage_pr, "--push requires --stage-pr")
    path = Path(args.upstreams or ROOT / "registry/upstreams.json").resolve()
    upstreams = registry(path)
    selected = [(name, item) for name, item in sorted(upstreams.items()) if item["tracking"] == "auto"]
    require(selected, "No automatic upstreams are configured")
    if args.stage_pr:
        require(not git("status", "--porcelain").stdout, "Stage updates from a clean checkout")
    work_dir = Path(args.work_dir).resolve() if args.work_dir else None
    with tempfile.TemporaryDirectory(prefix="stack-update-", dir=work_dir) as temp:
        scratch = Path(temp)
        with ThreadPoolExecutor(max_workers=4) as executor:
            fetched = list(executor.map(fetch_upstream, [(name, item, scratch) for name, item in selected]))
        if all(sha == upstreams[name]["pin"] for name, sha, *_ in fetched):
            for name, sha, *_ in fetched:
                print(f"{name}: current ({sha[:12]})")
            print("All automatic upstreams are current.")
            return
        candidate = scratch / "candidate"
        if args.stage_pr:
            git("worktree", "add", "--quiet", "--detach", str(candidate), "HEAD")
        else:
            shutil.copytree(ROOT, candidate, symlinks=True, ignore=shutil.ignore_patterns(
                ".git", ".local", ".context", "__pycache__",
            ))
            git("init", "--quiet", cwd=candidate)
        try:
            for name, item in sorted(upstreams.items()):
                if item["tracking"] == "pick-only":
                    print(f"{name}: pick-only")
            apply_updates(candidate, upstreams, fetched)
            if not args.stage_pr:
                print("Upstream check passed. No changes applied.")
                return
            suite = candidate / "tests/test_bundle_integrity_and_packs.py"
            if suite.is_file():
                run(sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", suite.name,
                    cwd=candidate, capture=False)
            ref = f"refs/heads/{UPSTREAM_BRANCH}"
            require(f"branch {ref}\n" not in git("worktree", "list", "--porcelain").stdout,
                    "The upstream branch is checked out")
            prior = git("rev-parse", "--verify", "--quiet", ref, check=False).stdout.strip()
            if prior:
                subject = git("show", "-s", "--format=%s", prior).stdout.strip()
                base = git("rev-parse", f"{prior}^").stdout.strip()
                require(subject == UPDATE_SUBJECT
                        and git("merge-base", "--is-ancestor", base, "HEAD", check=False).returncode == 0,
                        "The upstream branch contains a different history")
            git("add", "--", "skills", "registry", "THIRD_PARTY_NOTICES.md", cwd=candidate)
            changed = git("diff", "--cached", "--quiet", cwd=candidate, check=False).returncode
            require(changed == 1, "No tracked update staged")
            name = git("config", "user.name").stdout.strip()
            email = git("config", "user.email").stdout.strip()
            git("-c", f"user.name={name}", "-c", f"user.email={email}", "commit", "--quiet",
                "-m", UPDATE_SUBJECT, cwd=candidate)
            sha = git("rev-parse", "HEAD", cwd=candidate).stdout.strip()
            if prior and git("diff", "--quiet", prior, sha, check=False).returncode == 0:
                sha = prior
            git("update-ref", ref, sha, prior or "0" * 40)
            print(f"Staged {UPSTREAM_BRANCH} at {sha}.")
            if args.push:
                publish_update(UPSTREAM_BRANCH, "main", prior, sha)
        finally:
            if args.stage_pr:
                git("worktree", "remove", "--force", str(candidate))


def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    validate_args = commands.add_parser("validate")
    validate_args.add_argument("--refresh-catalog", action="store_true")
    sync_args = commands.add_parser("sync")
    sync_args.add_argument("--with-claude", action="store_true")
    sync_args.add_argument("--dry-run", action="store_true")
    sync_args.add_argument("--stage-only", nargs="?", const=True, default=False, metavar="DIR")
    doctor_args = commands.add_parser("doctor")
    doctor_args.add_argument("--json", action="store_true")
    for command in (sync_args, doctor_args):
        command.add_argument("--home")
        command.add_argument("--stage-dir")
    update_args = commands.add_parser("update")
    mode = update_args.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify upstream candidates without changing Stack (default)")
    mode.add_argument("--stage-pr", action="store_true")
    update_args.add_argument("--upstreams")
    update_args.add_argument("--work-dir")
    update_args.add_argument("--push", action="store_true")
    ingest_args = commands.add_parser("ingest", help="Reserved for the intake unit")
    ingest_args.add_argument("sources", nargs="*")
    ingest_args.add_argument("--track", action="store_true")
    ingest_args.add_argument("--json", action="store_true")
    return cli


def main():
    args = parser().parse_args()
    try:
        if args.command == "validate":
            validate(refresh=args.refresh_catalog)
        elif args.command == "sync":
            if isinstance(args.stage_only, str):
                require(not args.stage_dir, "Use either --stage-only DIR or --stage-dir DIR")
                args.stage_dir = args.stage_only
            sync(args)
        elif args.command == "doctor":
            doctor(args)
        elif args.command == "update":
            update(args)
        else:
            raise StackError("Ingestion is reserved for U7.")
    except (StackError, OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Stack: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
