import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKS = {"design-craft", "ios-craft"}


def run(*args, cwd=ROOT, env=None):
    return subprocess.run(args, cwd=cwd, env=env, check=True, capture_output=True, text=True, timeout=20).stdout


class BundleTests(unittest.TestCase):
    def test_roster_is_flat_and_retired_content_is_absent(self):
        found = {path.relative_to(ROOT) for path in ROOT.rglob("SKILL.md")}
        expected = {path.relative_to(ROOT) for path in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertEqual(found, expected)
        rows = json.loads((ROOT / "registry/catalog.json").read_text())["skills"]
        self.assertEqual({row["name"] for row in rows}, {path.parent.name for path in found})
        core_count = sum(row["core"] for row in rows)
        self.assertGreaterEqual(core_count, 20)
        self.assertLessEqual(core_count, 28)
        self.assertGreaterEqual(sum(row["name"].startswith("emil-") for row in rows), 18)
        self.assertLessEqual(len(rows), 60)
        paths = [*(ROOT / "skills").rglob("*"), *(ROOT / "packs").rglob("*"),
                 *(ROOT / "registry").rglob("*"), ROOT / "THIRD_PARTY_NOTICES.md"]
        for path in paths:
            self.assertNotIn("impeccable", path.name.lower())
            if path.is_file() and path.suffix in {".md", ".json", ".yaml", ".yml"}:
                self.assertNotIn("impeccable", path.read_text().lower(), path.relative_to(ROOT))

    def test_pack_rules_keep_explicit_platform_scope(self):
        for pack, platform, min_count in (
            ("design-craft", r"\b(?:web|css|browser|html|react|dom)\b", 7),
            ("ios-craft", r"\b(?:ios|swiftui|uikit|expo|apple mobile)\b", 6),
        ):
            folder = ROOT / "packs" / pack
            rules = [path for path in folder.glob("*.md") if path.name != "README.md"]
            self.assertGreaterEqual(len(rules), min_count)
            self.assertLessEqual(len(rules), 25)
            self.assertFalse(any(path.is_symlink() for path in folder.rglob("*")))
            scoped = [path for path in rules if pack == "ios-craft" or path.name.startswith("web-")]
            self.assertEqual(len(scoped), len(rules)) if pack == "ios-craft" else self.assertGreaterEqual(len(scoped), 3)
            for path in scoped:
                header = path.read_text().split("---", 2)[1]
                triggers = [line.strip()[2:] for line in header.splitlines() if line.strip().startswith("- ")]
                self.assertTrue(triggers, path.name)
                for trigger in triggers:
                    self.assertRegex(trigger.lower(), platform, path.name)

    def test_helpers_are_callable_from_an_external_directory(self):
        with tempfile.TemporaryDirectory(prefix="stack-helper-cwd-") as work:
            for helper, expected in (
                ("micro-branch/scripts/mb.py", "usage:"),
                ("illo/scripts/illo.py", "usage:"),
                ("blank-page/scripts/find_refs.py", "Reference finder"),
            ):
                with self.subTest(helper=helper):
                    self.assertIn(expected, run(sys.executable, str(ROOT / "skills" / helper), "--help", cwd=work))
            if shutil.which("node"):
                helper = ROOT / "skills/stageshow/scripts/film.mjs"
                self.assertIn("Film a stage", run("node", str(helper), "--help", cwd=work))

    def test_factory_binds_platform_gates_and_both_delivery_routes(self):
        factory = ROOT / "skills/stack-factory"
        entry = (factory / "SKILL.md").read_text()
        refs = factory / "references"
        stages = (refs / "ce-stage-contracts.md").read_text()
        profiles = (refs / "platform-profiles.md").read_text()
        studio = (refs / "studio-handoff.md").read_text()
        for name in ("ce-stage-contracts.md", "platform-profiles.md", "studio-handoff.md"):
            self.assertIn(f"references/{name}", entry)
        for marker in ("mode:return-to-caller", "candidate_commit_sha", "main...HEAD",
                       "mode:agent base:main", "--declared-only", "cross_model_review_mode: off"):
            self.assertIn(marker, stages)
        for platform, gate in (("web", "ce-test-browser"), ("ios", "ce-test-xcode"),
                               ("expo", "ce-test-xcode"), ("macos", "local-mac-app-acceptance")):
            profile = profiles.split(f"## {platform}\n", 1)[1].split("\n## ", 1)[0]
            self.assertIn(gate, profile)
        for marker in ("Studio Handoff Packet", "Save to code", "Canvas Delta", "1440px",
                       "390px", "mode:return-to-caller"):
            self.assertIn(marker, studio)

    def test_stageshow_keeps_the_verified_asset_set(self):
        stage = ROOT / "skills/stageshow"
        source = json.loads((stage / "source.json").read_text())
        self.assertTrue((stage / "NOTICE.md").is_file())
        self.assertTrue((stage / "LICENSE").is_file())
        for rel, record in source["files"].items():
            self.assertEqual(hashlib.sha256((stage / rel).read_bytes()).hexdigest(), record["sha256"], rel)


class CompoundPackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        home = Path.home()
        override = os.environ.get("STACK_TEST_PACKS_RESOLVER")
        antigravity = home / ".gemini/config/plugins/compound-engineering/skills/ce-setup/scripts/packs-resolve.py"
        cached = sorted((home / ".codex/plugins/cache/compound-engineering-plugin/compound-engineering")
                        .glob("*/skills/ce-setup/scripts/packs-resolve.py"), reverse=True)
        candidates = [Path(override)] if override else [antigravity, *cached]
        cls.resolver = next((path for path in candidates if path.is_file()), None)
        if not cls.resolver:
            raise unittest.SkipTest("Compound Engineering packs-resolve.py is unavailable")

    def verify_packs(self, repo, env):
        output = json.loads(run(sys.executable, str(self.resolver), cwd=repo, env=env))
        self.assertEqual({row["id"] for row in output["roots"]}, PACKS)
        self.assertTrue(all(row["nested_rule_shaped"] == 0 for row in output["roots"]))
        self.assertEqual(output["errors"], [])
        self.assertEqual(output["warnings"], [])
        declared = json.loads(run(sys.executable, str(self.resolver), "--declared-only", cwd=repo, env=env))
        self.assertIs(declared["declared"], True)
        self.assertEqual(declared["errors"], [])

    def test_resolves_in_root_and_secondary_git_worktree(self):
        with tempfile.TemporaryDirectory(prefix="stack-packs-") as temp:
            base = Path(temp)
            env = dict(os.environ, CE_PACKS_CACHE_ROOT=str(base / "cache"))
            self.verify_packs(ROOT, env)
            repo, linked = base / "origin", base / "linked"
            repo.mkdir()
            shutil.copytree(ROOT / "packs", repo / "packs")
            (repo / ".compound-engineering").mkdir()
            shutil.copyfile(ROOT / ".compound-engineering/config.yaml", repo / ".compound-engineering/config.yaml")
            run("git", "init", "-q", cwd=repo)
            run("git", "add", ".", cwd=repo)
            run("git", "-c", "user.name=Stack Fixture", "-c", "user.email=stack@example.invalid",
                "-c", "core.hooksPath=/dev/null", "commit", "-qm", "Pack fixture", cwd=repo)
            run("git", "-c", "core.hooksPath=/dev/null", "worktree", "add", "--detach", "-q",
                str(linked), "HEAD", cwd=repo)
            self.verify_packs(linked, env)


if __name__ == "__main__":
    unittest.main()
