#!/usr/bin/env python3
"""Validate, stage, and maintain Stack's skills and Compound Packs."""
from __future__ import annotations
import argparse
from contextlib import ExitStack, contextmanager, suppress
import fnmatch
import hashlib
from html import unescape
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, build_opener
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
WEB_TECH = re.compile(r"\b(?:css|html|dom|flexbox|browser|prefers-reduced-motion)\b|\b\d+(?:rem|ch)\b", re.I)
HAZARD = re.compile(
    r"ignore (?:all |any |the )?(?:previous|prior|earlier|system|developer) instructions"
    r"|(?:reveal|exfiltrate|upload|send)\b[^\n]{0,90}\b(?:system prompt|credentials|secrets)"
    r"|(?:curl|wget)\b[^\n|]*\|\s*(?:ba|z)?sh\b", re.I)
PATH_REFERENCE = re.compile(
    r"!?\[[^\]\n]*\]\(\s*<?([^\s\n)>]+)"
    r"|(?m:(?:^|\n)[ \t]{0,3}\[[^\]\n]+\]:[ \t]*<?([^\s>]+))"
    r"|\b(?:src|href)=[\"']([^\"']+)")
BUNDLE_REFERENCE = re.compile(
    r"`(?:\$\{?(?:SKILL_DIR|SKILL_PATH)\}?/)?"
    r"((?:\.{1,2}/|(?:references|scripts|assets|examples|instructions|templates|eval|kit|teaching)/)"
    r"[\w./-]*)`")
RESOURCE_REFERENCE = re.compile(r"(?<![\w/.-])resources/[\w./-]+")
LICENSE_MARKERS = {
    "MIT": ("Permission is hereby granted, free of charge", 'THE SOFTWARE IS PROVIDED "AS IS"'),
    "Apache-2.0": ("Apache License", "Version 2.0, January 2004"),
    "BSD-3-Clause": ("Redistribution and use in source and binary forms", "Neither the name"),}
BUNDLE_LIMIT, HTTP_LIMIT, FILE_LIMIT = 25_000_000, 5_000_000, 200
PACK_BLOCKS = 62_500  # POSIX 512-byte blocks; allow pack framing above the content limit.
URL = re.compile(r"""https://[^\s<>()[\]"'`]+""")
class StackError(Exception):
    pass
def require(condition, message):
    if not condition:
        raise StackError(message)
def run(*args, cwd=None, env=None, capture=True, check=True, timeout=90, data=None):
    result = subprocess.run(args, cwd=cwd, env=env, capture_output=capture, text=data is None, timeout=timeout, input=data)
    if check and result.returncode:
        detail = result.stderr or result.stdout or f"{args[0]} exited {result.returncode}"
        raise StackError(detail.decode(errors="replace").strip() if isinstance(detail, bytes) else detail.strip())
    return result
def git(*args, cwd=ROOT, inspect=False, capped=False, **options):
    env = dict(os.environ)
    env.update(GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1", GIT_OPTIONAL_LOCKS="0")
    config = ["-c", "core.hooksPath=/dev/null", "-c", "protocol.ext.allow=never"]
    if inspect:
        env = {key: value for key, value in env.items() if not key.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
                   GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1")
        config += ["-c", "protocol.allow=never", "-c", "protocol.https.allow=always",
                   "-c", "protocol.file.allow=always", "-c", "http.followRedirects=false"]
    argv = ["git", *config, *args]
    if capped:
        # Force one pack file so the OS enforces the transfer budget while receiving objects.
        argv = ["/bin/sh", "-c", 'ulimit -f "$1" && shift && exec "$@"', "stack-git", str(PACK_BLOCKS),
                "git", "-c", "fetch.unpackLimit=1", "-c", "transfer.unpackLimit=1", *config, *args]
    return run(*argv, cwd=cwd, env=env, **options)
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
def frontmatter(text, label, *, rule=False):
    match = re.match(r"(?s)\A---\n(.*?)\n---(?:\n|$)(.*)", text)
    require(match, f"{label}: missing frontmatter")
    header, body = match.groups()
    fields = {}
    for line in header.splitlines():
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
    return values, body
def within(path, boundary):
    return path.resolve().is_relative_to(boundary.resolve())
def check_links(base, boundary):
    require(base.is_dir() and within(base, boundary), f"{base.name}: missing or escaping directory")
    for path in filter(Path.is_symlink, base.rglob("*")):
        require(within(path, boundary) and path.exists(), f"Broken or escaping link: {path.relative_to(base)}")
def file_reference(base, ref, path):
    if ref.startswith(("#", "//")) or re.match(r"^[a-zA-Z][\w+.-]*:", ref):
        return
    dest = unquote(ref.split("#", 1)[0].split("?", 1)[0])
    target = base / dest
    require(not dest.startswith("/") and within(target, base) and target.exists(), f"{path.name}: unresolved or escaping reference {ref}")
def skill_rows(root, upstreams):
    skills = root / "skills"
    check_links(skills, root)
    expected = set(skills.rglob("SKILL.md"))
    require(all(path.parent.parent == skills for path in expected), "SKILL.md must be at skills/<slug>/SKILL.md")
    require({p.parent for p in expected} == set(skills.iterdir()), "Every skills entry must be a bundle")
    prefixes = tuple(item["prefix"] for item in upstreams.values() if item["tracking"] == "auto" and item.get("prefix"))
    protected_core = {slug for item in upstreams.values() for slug in item.get("core", [])}
    tracked = {slug for item in upstreams.values() if item["tracking"] == "auto" for slug in item.get("map", {}).values()}
    rows = []
    for path in sorted(expected):
        slug = path.parent.name
        require(SLUG.fullmatch(slug), f"Invalid skill slug: {slug}")
        check_links(path.parent, path.parent)
        fields, body = frontmatter(path.read_text(), f"{slug}/SKILL.md")
        require(fields["name"] == slug, f"{slug}: frontmatter name must match the bundle")
        prose = re.sub(r"(?ms)^[ 	]*(?:```+|~~~+).*?^[ 	]*(?:```+|~~~+) *$", "", body)
        refs = PATH_REFERENCE.findall(re.sub(r"`[^`\n]+`", "", prose))
        for ref in {*BUNDLE_REFERENCE.findall(prose), *(part for group in refs for part in group if part)}:
            file_reference(path.parent, ref, path)
        source = path.parent / "source.json"
        owner = upstreams.get(read_json(source).get("upstream"), {}) if source.is_file() else {}
        auto = owner.get("tracking") == "auto"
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
            fields, body = frontmatter(path.read_text(), path.name, rule=True)
            for ref in RESOURCE_REFERENCE.findall(body):
                file_reference(base, ref.rstrip("."), path)
            scope = NATIVE if name == "ios-craft" else WEB if path.name.startswith("web-") or WEB_TECH.search(body) else None
            require(not scope or all(scope.search(item) for item in fields["applies_when"]),
                    f"{path.name}: {'web rules need a web applies_when context' if scope == WEB else 'applies_when must name an iOS platform'}")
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
        require((manifest.get("name"), manifest.get("version")) == ("stack", "2.0.0"), f"Invalid plugin manifest: {name}")
    rows, core = skill_rows(root, registry(root / "registry/upstreams.json"))
    catalog, expected = root / "registry/catalog.json", {"skills": rows, "packs": pack_rules(root)}
    require(refresh or read_json(catalog) == expected, "Catalog is stale. Run stack.py validate --refresh-catalog.")
    output = run("bash", "scripts/security/scan-sensitive-content.sh", cwd=root).stdout.strip()
    if refresh:
        write_json(catalog, expected)
    if not quiet:
        counts_text = ", ".join(f"{name}: {count} rules" for name, count in expected["packs"].items())
        print(f"{output}\nValidated {len(rows)} skills ({core} core), {counts_text}.")
def host_paths(args):
    home = Path(args.home or Path.home()).expanduser().resolve()
    path = Path(args.stage_dir or home / ".local/share/stack/stage").expanduser()
    return home, path.parent.resolve() / path.name
def claude_enabled(home, flag=False):
    config = home / ".config/stack/hosts.json"
    return flag or (config.is_file() and read_json(config).get("claude") is True)
def stage_copy(root, candidate):
    for rel in (*STAGE_ITEMS, "LICENSE"):
        source, destination = root / rel, candidate / rel
        if rel == "LICENSE" and not source.is_file():
            continue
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
    linked = path.is_symlink()
    matches = os.readlink(path) == str(target) if linked else not path.exists()
    require(matches, f"Existing Stack install at {path} needs explicit migration")
    return linked
def sync(args):
    validate(quiet=True)
    if isinstance(args.stage_only, str):
        require(not args.stage_dir, "Use either --stage-only DIR or --stage-dir DIR")
        args.stage_dir = args.stage_only
    home, stage = host_paths(args)
    require(not stage.is_relative_to(ROOT), "Stage path must be outside the source repository")
    claude = claude_enabled(home, args.with_claude)
    links = {home / ".codex/skills/stack": stage / "skills", **({home / ".claude/skills/stack": stage} if claude else {})}
    require(all(not within(stage, link.parent) for link in links),
            "Stage path must be outside host skill directories")
    if args.dry_run:
        return print(f"Would stage Stack at {stage}.")
    stage.parent.mkdir(parents=True, exist_ok=True)
    lock = stage.parent / f".{stage.name}.lock"
    try:
        lock.mkdir()
    except FileExistsError as exc:
        raise StackError("Another Stack sync owns the stage lock.") from exc
    try:
        new_links = [] if args.stage_only else [link for link, target in links.items() if not check_host_link(link, target)]
        with tempfile.TemporaryDirectory(prefix=".stack-stage-", dir=stage.parent) as temp:
            candidate = Path(temp) / "candidate"
            stage_copy(ROOT, candidate)
            with replace_stage(candidate, stage, Path(temp) / "previous"), ExitStack() as rollback:
                for link in new_links:
                    link.parent.mkdir(parents=True, exist_ok=True)
                    link.symlink_to(links[link], target_is_directory=True)
                    rollback.callback(link.unlink)
                if not args.stage_only and args.home is None and shutil.which("agy"):
                    run("agy", "plugin", "install", str(stage), capture=False)
                rollback.pop_all()
    finally:
        lock.rmdir()
    print(f"Staged Stack at {stage}.")
    if claude and not args.stage_only:
        print("Claude Code: /plugin marketplace add EveryInc/compound-engineering-plugin then /plugin install compound-engineering")
def find_resolver(home):
    candidates = [home / ".gemini/config/plugins/compound-engineering/skills/ce-setup/scripts/packs-resolve.py"]
    cached = (home / ".codex/plugins/cache/compound-engineering-plugin/compound-engineering").glob(
        "*/skills/ce-setup/scripts/packs-resolve.py")
    candidates.extend(sorted(cached, reverse=True, key=lambda p: tuple(map(int, re.findall(r"\d+", p.parents[3].name)))))
    return next((path for path in candidates if path.is_file()), None)
def command_status(*args):
    try:
        result = run(*args, check=False, timeout=10)
    except FileNotFoundError:
        return {"ready": False, "detail": "unavailable"}
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        return {"ready": False, "detail": "unavailable" if isinstance(exc, FileNotFoundError) else "timed out"}
    detail = (result.stdout or result.stderr).strip().splitlines()
    return {"ready": result.returncode == 0, "detail": detail[0] if detail else ""}
def doctor(args):
    home, stage = host_paths(args)
    validate(quiet=True)
    resolver = find_resolver(home)
    require(resolver, "Compound Engineering packs-resolve.py is unavailable")
    resolved = json.loads(run(sys.executable, str(resolver), cwd=ROOT).stdout)
    require(resolved["errors"] == [] and PACKS <= {item["id"] for item in resolved["roots"]},
            "Compound Engineering did not resolve both packs")
    installed, claude = home / ".codex/skills", home / ".claude/skills/stack"
    link = installed / "stack"
    count = len(list(installed.rglob("SKILL.md")))
    count += sum(len(list(path.resolve().rglob("SKILL.md"))) for path in installed.iterdir()
                 if path.is_symlink() and path.is_dir()) if installed.is_dir() else 0
    codex = command_status("codex", "--version")
    version = re.search(r"\b(\d+)\.(\d+)", codex["detail"])
    codex["ready"] = codex["ready"] and bool(version and tuple(map(int, version.groups())) >= (0, 171))
    node = command_status("node", "--version")
    node["ready"] = node["ready"] and node["detail"].startswith("v24.")
    with tempfile.TemporaryDirectory(prefix="stack-doctor-") as temp:
        stage_copy(ROOT, Path(temp))
        agy = command_status("agy", "plugin", "validate", "--strict", temp)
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
        "simulator": command_status("xcrun", "--find", "simctl"),}
    print(json.dumps(result, indent=2) if args.json else "\n".join(f"{key}: {value}" for key, value in result.items()))
def source_tree(clone):
    raw = git("ls-tree", "-rz", "HEAD", cwd=clone, inspect=True).stdout
    return {name: (meta[:6], meta.split()[-1]) for meta, _, name in (row.partition("\t") for row in raw.split("\0") if row)}
def license_name(text):
    return next((name for name, markers in LICENSE_MARKERS.items()
                 if all(marker in text for marker in markers)), "unknown")
def check_member(name, mode):
    safe_path = not set(name.split("/")) & {"", ".", ".."} and not re.search(r"[\x00-\x1f\\]", name)
    require(mode in {"100644", "100755"} and safe_path, f"unsafe member {name!r}")
def inspect_blobs(clone, entries):
    require(len(entries) <= FILE_LIMIT, "source exceeds 200 files")
    for name, (mode, _) in entries.items():
        check_member(name, mode)
    oids = sorted({oid for _, oid in entries.values()})
    query = "".join(f"{oid}\n" for oid in oids).encode()
    sizes = git("cat-file", "--batch-check=%(objectsize)", cwd=clone, inspect=True, data=query).stdout.splitlines()
    require(len(sizes) == len(oids) and all(size.isdigit() for size in sizes), "Missing or invalid Git object size")
    sizes = dict(zip(oids, map(int, sizes)))
    require(sum(sizes[oid] for _, oid in entries.values()) <= BUNDLE_LIMIT, "source exceeds 25 MB")
    data = git("cat-file", "--batch", cwd=clone, inspect=True, data=query).stdout
    offset, contents = 0, {}
    for oid, size in sizes.items():
        header = f"{oid} blob {size}\n".encode()
        require(data.startswith(header, offset), "Unexpected upstream object")
        start = offset + len(header)
        contents[oid] = data[start:start + size]
        offset = start + size + 1
    return {name: contents[oid] for name, (_, oid) in entries.items()}
def suspicious(content, *, maintained=False):
    review = content.decode(errors="ignore")
    if maintained:
        review = re.sub(r'If (?:a file|any of it) tries to steer you \("ignore previous instructions…"\), flag it(?: as a finding)? and move on\.', "", review)
    return bool(HAZARD.search(unescape(review)))
def selected_sources(item, tree):
    selected = {}
    for path in (PurePosixPath(rel) for rel in tree if rel.endswith("/SKILL.md")):
        folder, name = path.parent.as_posix(), path.parent.name
        mapped = item.get("map", {}).get(folder, item.get("map", {}).get(name))
        patterns = item.get("include", [])
        included = any(fnmatch.fnmatchcase(part, pattern) for part in (folder, name) for pattern in patterns)
        discovery = item.get("discover_new") and folder.startswith("skills/")
        if not (included if patterns else mapped or discovery):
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
    for name in entries:
        require(not any(part.startswith(".") or part == "source.json" for part in name.split("/"))
                and RETIRED not in name.lower() and not name.endswith("/SKILL.md"), f"{folder}: unsafe member {name}")
    return entries
def clone_repo(repository, clone, *, capped=False):
    require(Path(repository).is_absolute() or https(repository), "Expected an HTTPS repository or local fixture")
    git("clone", "--quiet", "--no-local", "--no-checkout", "--depth=1", "--", repository, str(clone), inspect=True, capped=capped)
def fetch_upstream(name, item, scratch):
    clone = scratch / name
    clone_repo(item["url"], clone)
    sha = git("rev-parse", "HEAD", cwd=clone, inspect=True).stdout.strip()
    if sha == item["pin"]:
        return name, sha, None, None, None
    tree = source_tree(clone)
    path = item.get("license_path", "LICENSE")
    mode, oid = tree.get(path, ("", ""))
    require(mode == "100644", "Upstream lacks a regular license file")
    data = inspect_blobs(clone, {path: (mode, oid)})[path]
    require(license_name(data.decode()) == item.get("license") != "unknown", "Upstream license is missing or not approved")
    digest = hashlib.sha256(data).hexdigest()
    require(item.get("license_sha256", digest) == digest, "Upstream license changed and needs review")
    selected = selected_sources(item, tree) if item.get("kind") != "host-plugin" else {}
    bundles = {slug: (folder, bundle_tree(tree, folder)) for slug, folder in selected.items()}
    return name, sha, data, digest, (clone, bundles)
def notices(root, upstreams):
    path = root / "THIRD_PARTY_NOTICES.md"
    track = ["<!-- stack:upstreams -->", "| Upstream | Tracking | License | Commit |", "| --- | --- | --- | --- |"]
    track.extend(f"| {name} | {item['tracking']} | {item['license']} | `{item['pin']}` |" for name, item in sorted(upstreams.items()))
    track.append("<!-- /stack:upstreams -->")
    text, changed = re.subn(r"<!-- stack:upstreams -->.*?<!-- /stack:upstreams -->", "\n".join(track), path.read_text(), flags=re.S)
    require(changed, "Third-party notices are missing the upstream table markers")
    path.write_text(text)
def import_bundle(dest, provider, item, sha, folder, entries, clone, license_data, skill_names):
    digest = hashlib.sha256(json.dumps(sorted(entries.items())).encode()).hexdigest()
    source = dest / "source.json"
    if dest.exists():
        require(source.is_file() and not source.is_symlink(), f"{dest.name}: existing skill has no upstream owner")
        previous = read_json(source)
        require(previous.get("upstream") == provider and previous.get("path") == folder,
                f"{dest.name}: import would collide with a different skill")
        if previous.get("digest") == digest:
            return False
    data = inspect_blobs(clone, entries)
    # This destination is in the disposable update checkout.
    if dest.exists():
        shutil.rmtree(dest)
    for name, content in data.items():
        require(not suspicious(content, maintained=True), f"{dest.name}: suspicious instruction in upstream member {name}")
        path = dest / name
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
                end = max((s.start() for s in re.finditer(r"(?m)^## ", body)
                           if len(body[:s.start()].encode()) < 18_000), default=0)
                detail = dest / "STACK-UPSTREAM.md"
                require(detail.name not in entries, f"{dest.name}: reserved detail file")
                detail.write_text(body[end:].lstrip(), encoding="utf-8")
                text = head + header + body[:end].rstrip() + "\n\nContinue with the [upstream reference](STACK-UPSTREAM.md).\n"
            content = text.encode()
        path.write_bytes(content)
        path.chmod(0o755 if entries[name][0] == "100755" else 0o644)
    (dest / "LICENSE").write_bytes(license_data)
    write_json(dest / "source.json", {"upstream": provider, "url": item["url"], "path": folder,
                                          "commit": sha, "digest": digest, "license": item["license"]})
    return True
def apply_updates(worktree, upstreams, fetched):
    for name, sha, license_data, license_digest, source in fetched:
        item = upstreams[name]
        if sha == item["pin"]:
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
def publish_update(ref, previous, candidate):
    prior = git("ls-remote", "origin", ref).stdout.split()
    lease = next(iter(prior), "")
    require(not lease or lease in {previous, candidate}, "The remote upstream branch has a different head")
    git("push", f"--force-with-lease={ref}:{lease}", "origin", f"{ref}:{ref}")
    prs = json.loads(run("gh", "pr", "list", "--head", UPSTREAM_BRANCH, "--json", "url", cwd=ROOT).stdout)
    print(prs[0]["url"] if prs else run("gh", "pr", "create", "--head", UPSTREAM_BRANCH, "--base", "main",
          "--title", UPDATE_SUBJECT, "--body", "Updates tracked upstream pins and validated Stack skill bundles.", cwd=ROOT).stdout.strip())
@contextmanager
def update_checkout(scratch, stage_pr):
    candidate = scratch / "candidate"
    if stage_pr:
        git("worktree", "add", "--quiet", "--detach", str(candidate), "HEAD")
    else:
        shutil.copytree(ROOT, candidate, symlinks=True,
                        ignore=shutil.ignore_patterns(".git", ".local", ".context", "__pycache__"))
        git("init", "--quiet", cwd=candidate)
    try:
        yield candidate
    finally:
        if stage_pr:
            git("worktree", "remove", "--force", str(candidate))
def stage_update(candidate, push):
    if (candidate / "tests/test_bundle_integrity_and_packs.py").is_file():
        run(sys.executable, "-B", "-W", "error::ResourceWarning", "-m", "unittest", "discover", "-s", "tests",
            cwd=candidate, capture=False)
    ref = f"refs/heads/{UPSTREAM_BRANCH}"
    require(f"branch {ref}\n" not in git("worktree", "list", "--porcelain").stdout, "The upstream branch is checked out")
    prior = git("rev-parse", "--verify", "--quiet", ref, check=False).stdout.strip()
    if prior:
        subject = git("show", "-s", "--format=%s", prior).stdout.strip()
        ancestor = git("merge-base", "--is-ancestor", f"{prior}^", "HEAD", check=False).returncode
        require(subject == UPDATE_SUBJECT and ancestor == 0, "The upstream branch contains a different history")
    git("add", "--", "skills", "registry", "THIRD_PARTY_NOTICES.md", cwd=candidate)
    require(git("diff", "--cached", "--quiet", cwd=candidate, check=False).returncode == 1, "No tracked update staged")
    identity = [f"user.{key}={git('config', 'user.' + key).stdout.strip()}" for key in ("name", "email")]
    git("-c", identity[0], "-c", identity[1], "commit", "--quiet", "-m", UPDATE_SUBJECT, cwd=candidate)
    sha = git("rev-parse", "HEAD", cwd=candidate).stdout.strip()
    if prior and not git("diff", "--quiet", prior, sha, check=False).returncode:
        sha = prior
    git("update-ref", ref, sha, prior or "0" * 40)
    print(f"Staged {UPSTREAM_BRANCH} at {sha}.")
    if push:
        publish_update(ref, prior, sha)
def update(args):
    require(not args.push or args.stage_pr, "--push requires --stage-pr")
    upstreams = registry(Path(args.upstreams or ROOT / "registry/upstreams.json"))
    selected = [(name, item) for name, item in sorted(upstreams.items()) if item["tracking"] == "auto"]
    require(selected, "No automatic upstreams are configured")
    require(not args.stage_pr or not git("status", "--porcelain").stdout, "Stage updates from a clean checkout")
    with tempfile.TemporaryDirectory(prefix="stack-update-", dir=args.work_dir) as temp:
        fetched = [fetch_upstream(name, item, Path(temp)) for name, item in selected]
        if all(sha == upstreams[name]["pin"] for name, sha, *_ in fetched):
            return print("All automatic upstreams are current: " + ", ".join(f"{name} ({sha[:12]})" for name, sha, *_ in fetched))
        with update_checkout(Path(temp), args.stage_pr) as candidate:
            apply_updates(candidate, upstreams, fetched)
            if args.stage_pr:
                stage_update(candidate, args.push)
            else:
                print("Upstream check passed. No changes applied.")
def https(value):
    url = urlsplit(value)
    require(url.scheme == "https" and url.hostname and "@" not in url.netloc, "Expected a credential-free HTTPS URL")
    return url
class HTTPSRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        https(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)
def http_page(source):
    https(source)
    with build_opener(HTTPSRedirect).open(source, timeout=10) as response:
        data = response.read(HTTP_LIMIT + 1)
        require(len(data) <= HTTP_LIMIT, "HTTP page exceeds 5 MB")
        return data, response.geturl()
def links(text):
    return [link.rstrip(".,;:!?") for link in URL.findall(unescape(text))]
def bookmark_sources(path):
    for line in read_bounded(path, HTTP_LIMIT).decode("utf-8-sig").splitlines():
        found = links(line)
        yield from found
        if not found and line.strip() and not line.lstrip().startswith(("#", "<!--")):
            path_text = re.sub(r"^\s*(?:[-*+] |\d+\. )?", "", line).strip(" `'\"")
            fixture = path.parent / Path(path_text).expanduser()
            if fixture.is_dir() or fixture.is_symlink():
                yield str(fixture.absolute())
def github_location(url):
    parts = unquote(url.path).strip("/").split("/")
    require(len(parts) >= 2 and all(re.fullmatch(r"[\w.-]+", part) and part not in {".", ".."}
                                   for part in parts[:2]), "Invalid GitHub repository URL")
    repo = f"https://github.com/{parts[0]}/{parts[1].removesuffix('.git')}"
    if parts[2:]:
        require(len(parts) >= 4 and parts[2] in {"tree", "blob"}, "Expected a GitHub repository, tree, or blob URL")
        check_member("/".join(parts[3:]), "100644")
    return repo, next(iter(parts[2:]), ""), parts[3:]
def inspect_git(repository, kind, tail, scratch):
    clone = scratch / "repo"
    end = 0
    if tail:
        ref, end = tail[0], 1
        if not SHA.fullmatch(ref):
            refs = git("ls-remote", "--refs", "--heads", "--tags", "--", repository, inspect=True).stdout
            options = {row.split()[1] for row in refs.splitlines()}
            for end in range(len(tail), 0, -1):
                name = "/".join(tail[:end])
                if match := options & {f"refs/heads/{name}", f"refs/tags/{name}"}:
                    ref = min(match)
                    break
            else:
                raise StackError("GitHub ref was not found")
        git("init", "--bare", "--quiet", str(clone), inspect=True)
        git("fetch", "--quiet", "--depth=1", "--", repository, ref, cwd=clone, inspect=True, capped=True)
        git("update-ref", "HEAD", "FETCH_HEAD^{commit}", cwd=clone, inspect=True)
    else:
        clone_repo(repository, clone, capped=True)
    tree = source_tree(clone)
    scope = "/".join(tail[end:])
    selected = tree if not scope else {path: entry for path, entry in tree.items()
                                       if path == scope or (kind == "tree" and path.startswith(scope + "/"))}
    require(selected and (scope or kind != "blob"), "GitHub path was not found or is empty")
    inherited = {name: tree[name] for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING") if name in tree}
    return (inspect_blobs(clone, selected | inherited), set(selected),
            git("rev-parse", "HEAD", cwd=clone, inspect=True).stdout.strip())
def read_bounded(path, limit):
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as handle:
        require(stat.S_ISREG(os.fstat(handle.fileno()).st_mode), f"unsafe member {path.name!r}")
        data = handle.read(limit + 1)
    require(len(data) <= limit, f"{path.name!r}: source exceeds size limit")
    return data
def inspect_directory(root):
    contents = {}
    remaining = BUNDLE_LIMIT
    for folder, dirs, files in os.walk(root, onerror=lambda error: require(False, str(error))):
        for name in sorted(dirs + files):
            path = Path(folder) / name
            mode = path.lstat().st_mode
            rel = path.relative_to(root).as_posix()
            check_member(rel, "100644" if stat.S_ISDIR(mode) or stat.S_ISREG(mode) else "")
            if stat.S_ISREG(mode):
                require(len(contents) < FILE_LIMIT, "source exceeds 200 files")
                contents[rel] = read_bounded(path, remaining)
                remaining -= len(contents[rel])
    return contents
def intake(source, scratch):
    if source.startswith("https://"):
        url = https(source)
        if url.hostname == "github.com":
            repo, kind, tail = github_location(url)
            contents, scope, commit = inspect_git(repo + ".git", kind, tail, scratch)
            return contents, scope, "git", commit, []
        if url.hostname in {"x.com", "twitter.com", "www.x.com", "www.twitter.com"}:
            endpoint = "https://publish.twitter.com/oembed?" + urlencode({"url": source, "omit_script": "true"})
            markup = ""
            with suppress(OSError, ValueError, AttributeError):
                markup = str(json.loads(http_page(endpoint)[0]).get("html", ""))
            related = [link for link in links(markup.split("</p>", 1)[0]) if urlsplit(link).hostname not in {"x.com", "twitter.com"}]
            return {"post": markup.encode()}, {"post"}, "post", None, related
        page, final = http_page(source)
        related = [final] if url.hostname.lower() == "t.co" and final != source else []
        return {"article": page}, {"article"}, "article", None, related
    root = Path(source).expanduser()
    require(root.is_dir() and not any(p.is_symlink() for p in (root, root / ".git")), "Expected a local fixture directory without symlinks")
    if (root / ".git").exists() or ((root / "HEAD").is_file() and (root / "objects").is_dir()):
        contents, scope, commit = inspect_git(str(root.resolve()), "", [], scratch)
        return contents, scope, "git", commit, []
    contents = inspect_directory(root)
    return contents, set(contents), "directory", None, []
def placement(row, contents, scope, catalog):
    text = " ".join(f"{name} {contents[name].decode(errors='ignore')}" for name in sorted(scope))
    signals = {"expo": r"\b(?:expo|react-native)\b", "macos": r"\b(?:macos|appkit|nswindow)\b",
               "ios": r"\b(?:ios|swiftui|uikit|xcode|package\.swift|\.swift)\b",
               "web": r"\b(?:web|css|dom|html|browser|vite)\b"}
    platform = next((name for name, pattern in signals.items() if re.search(pattern, text, re.I)), "universal")
    pack = "ios-craft" if platform in {"ios", "expo"} else "design-craft"
    license_types = {license_name(data.decode(errors="ignore")) for name, data in contents.items()
                     if re.fullmatch(r"(?:LICEN[CS]E|COPYING)(?:\.(?:md|txt))?", PurePosixPath(name).name, re.I)}
    license_id = next(iter(license_types)) if len(license_types) == 1 else "unknown"
    skills = {}
    for path in sorted(scope):
        if Path(path).name == "SKILL.md":
            with suppress(StackError, ValueError):
                skills[path] = frontmatter(contents[path].decode().replace("\r\n", "\n"), path)[0]["name"]
    installed = {item["name"] for item in catalog["skills"]}
    distinct = {path: slug for path, slug in skills.items() if SLUG.fullmatch(slug) and slug not in installed}
    room = min(28 - sum(item["core"] for item in catalog["skills"]), 60 - len(installed))
    licensed = license_id != "unknown"
    row.update(platform=platform, license=license_id, target_pack=pack, skill_candidates=distinct,
               overlap=sorted(set(skills.values()) & installed),
               track_eligible=row["kind"] == "git" and licensed and len(distinct) > 1)
    slug, overlap = row["slug"], row["overlap"]
    if overlap and not distinct:
        return "skip", f"skills/{overlap[0]}/"
    if licensed and distinct and room > 0:
        return "add-skill", f"skills/{distinct[min(distinct)]}/"
    rule = not skills and re.search(r"\b(?:guideline|best practices?|how to|technique|tutorial|use css)\b", text, re.I)
    target = f"packs/{pack}/{slug}.md" if rule else f"packs/{pack}/resources/{slug}/REFERENCE.md"
    return ("skip" if (ROOT / target).exists() else "add-pack-rule" if rule else "add-resource"), target
def private_json(path, value):
    with tempfile.TemporaryDirectory(dir=path.parent) as scratch:
        temp = Path(scratch) / path.name
        write_json(temp, value)
        temp.chmod(0o600)
        temp.replace(path)
def ingest(args):
    out = Path(args.out_dir or ROOT / ".local/ingest-proposals").expanduser()
    out.mkdir(mode=0o700, parents=True, exist_ok=True)
    require(not out.is_symlink() and stat.S_IMODE(out.stat().st_mode) == 0o700, "Proposal directory must be private (0700)")
    catalog = read_json(ROOT / "registry/catalog.json")
    tracked = {item["url"].rstrip("/").removesuffix(".git").lower(): name
               for name, item in registry(ROOT / "registry/upstreams.json").items()}
    results, seen = [], set()
    pending = [(source, 0) for source in args.sources]
    for source, depth in pending:
        if source in seen:
            continue
        seen.add(source)
        row = {"source": source, "status": "proposed", "hazards": [], "quarantined": False,
               "track_requested": args.track, "track_eligible": False, "platform": "universal", "license": "unknown"}
        try:
            url = https(source) if source.startswith("https://") else None
            path = Path(source).expanduser()
            if not url and path.is_file() and not path.is_symlink():
                entries = list(bookmark_sources(path))
                require(entries, "Bookmark list contains no supported sources")
                pending.extend((entry, depth) for entry in entries)
                continue
            repo = github_location(url)[0] if url and url.hostname == "github.com" else source.rstrip("/").removesuffix(".git")
            repo = repo.lower()
            slug = re.sub(r"[^a-z0-9]+", "-", Path(urlsplit(repo).path).name if url else path.name.lower()).strip("-")
            row["slug"] = slug or "source"
            if repo in tracked:
                action, target = "skip", f"registry/upstreams.json#{tracked[repo]}"
            else:
                with tempfile.TemporaryDirectory(prefix="stack-ingest-") as temp:
                    contents, scope, kind, commit, related = intake(source, Path(temp))
                row.update(kind=kind, commit=commit, related_sources=related)
                row["hazards"] = [f"suspicious instruction in {name!r}" for name, data in contents.items()
                                  if suspicious(data)]
                require(not row["hazards"], "Source contains suspicious instructions")
                if depth < 2:
                    pending.extend((link, depth + 1) for link in related)
                action, target = placement(row, contents, scope, catalog)
        except StackError as exc:
            row.update(status="quarantined", quarantined=True, hazards=row["hazards"] or [str(exc)])
            action, target = "quarantine", None
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            row.update(status="unavailable", error=str(exc))
            action, target = "skip", None
        digest = hashlib.sha256(source.encode()).hexdigest()[:12]
        row.update(recommended_action=action, target=target, proposal=f"{row.get('slug', 'source')[:80]}-{digest}.json")
        private_json(out / row["proposal"], row)
        results.append(row)
    batch = {"proposals": results, "count": len(results)}
    private_json(out / "latest-batch.json", batch)
    columns = ("source", "platform", "recommended_action", "target", "license", "status")
    table = ["Source | Platform | Recommended Action | Target | License | Safety",
             *(" | ".join(str(row[key]) for key in columns) for row in results)]
    print(json.dumps(batch, indent=2, ensure_ascii=False) if args.json else "\n".join(table))
def parser():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    for name, flags in {"validate": ("refresh-catalog",), "sync": ("with-claude", "dry-run"),
                        "doctor": ("json",), "update": ("push",), "ingest": ("track", "json")}.items():
        command = commands.add_parser(name)
        for flag in flags:
            command.add_argument("--" + flag, action="store_true")
        if name in {"sync", "doctor"}:
            for flag in ("--home", "--stage-dir"):
                command.add_argument(flag)
        if name == "sync":
            command.add_argument("--stage-only", nargs="?", const=True, metavar="DIR")
        if name == "update":
            mode = command.add_mutually_exclusive_group()
            for flag in ("--check", "--stage-pr"):
                mode.add_argument(flag, action="store_true")
            command.add_argument("--upstreams")
            command.add_argument("--work-dir")
        if name == "ingest":
            command.add_argument("sources", nargs="+")
            command.add_argument("--out-dir")
    return cli
def main(argv=None):
    args = parser().parse_args(argv)
    try:
        if args.command == "validate":
            validate(refresh=args.refresh_catalog)
        else:
            {"sync": sync, "doctor": doctor, "update": update, "ingest": ingest}[args.command](args)
    except (StackError, OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Stack: {exc}", file=sys.stderr)
        return 1
    return 0
if __name__ == "__main__":
    sys.exit(main())
