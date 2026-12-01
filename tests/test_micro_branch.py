"""Exercise micro-branch through its CLI in isolated local repositories."""
from contextlib import redirect_stdout
import importlib.util
import io
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

MB = Path(__file__).resolve().parents[1] / "skills/micro-branch/scripts/mb.py"
SPEC = importlib.util.spec_from_file_location("micro_branch", MB)
micro_branch = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(micro_branch)


class MicroBranchTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.repo = self.root / "project"
        self.repo.mkdir()
        git_settings = patch.dict(os.environ, {
            "GIT_AUTHOR_NAME": "Fixture Author",
            "GIT_COMMITTER_NAME": "Fixture Author",
            "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
            "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
            "GIT_CONFIG_COUNT": "3",
            "GIT_CONFIG_KEY_0": "core.hooksPath",
            "GIT_CONFIG_VALUE_0": os.devnull,
            "GIT_CONFIG_KEY_1": "commit.gpgsign",
            "GIT_CONFIG_VALUE_1": "false",
            "GIT_CONFIG_KEY_2": "tag.gpgsign",
            "GIT_CONFIG_VALUE_2": "false",
        })
        git_settings.start()
        self.addCleanup(git_settings.stop)
        self.git("init", "-q", "-b", "main")
        (self.repo / "index.html").write_text("<h1>Original</h1>\n")
        self.git("add", "index.html")
        self.git("commit", "-qm", "Base")
        self.base = self.git("rev-parse", "HEAD")
        self.mb("init", "--max-takes", "9", "--frame-size", "1280x800")
        self.round = self.mb("round", "new", "layout", "--question", "Which layout?")["round"]["id"]

    def git(self, *args, cwd=None):
        return subprocess.run(
            ["git", *args], cwd=cwd or self.repo, check=True, capture_output=True, text=True,
        ).stdout.strip()

    def mb(self, *args, status=0):
        output = io.StringIO()
        old_cwd = Path.cwd()
        try:
            os.chdir(self.repo)
            with redirect_stdout(output):
                code = micro_branch.main(list(args))
        finally:
            os.chdir(old_cwd)
        self.assertEqual(code, status, output.getvalue())
        return json.loads(output.getvalue())

    def take(self, slug):
        return self.mb("take", "new", self.round, slug)["take"]

    def pick(self, take, branch, status=0):
        return self.mb("pick", f"{self.round}/{take['id']}", "--into", branch, status=status)

    def assert_main_unchanged(self):
        self.assertEqual(self.git("rev-parse", "refs/heads/main"), self.base)
        self.assertEqual(self.git("branch", "--show-current"), "main")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_nine_takes_and_responsive_board(self):
        self.assertEqual(self.mb("init", "--max-takes", "10", status=2)["error"],
                         "--max-takes must be between 1 and 9")
        # Seed the existing takes to exercise the ninth real allocation without
        # checking out and rebuilding nine identical Git trees.
        repo = micro_branch.Repo(self.repo)
        with micro_branch.locked_state(repo) as state:
            takes = state["rounds"][self.round]["takes"]
            for n in range(1, 9):
                take_id = f"t{n}-layout"
                takes[take_id] = {
                    "id": take_id, "n": n, "slug": "layout", "note": "",
                    "branch": f"mb/{self.round}/{take_id}", "status": "published",
                    "frame": {"path": f"frames/{self.round}/{take_id}"},
                }
        ninth = self.take("ninth")
        self.assertEqual(ninth["n"], 9)
        self.assertIn("limit 9", self.mb("take", "new", self.round, "ten", status=2)["error"])
        self.addCleanup(self.mb, "canvas", "stop")
        self.mb("publish", f"{self.round}/{ninth['id']}")
        board = Path(self.mb("canvas", "render")["path"]).read_text()
        self.assertIn("grid-template-columns:repeat(3, minmax(0, 1fr))", board)
        self.assertIn("grid-template-columns:repeat(2, minmax(0, 1fr))", board)
        self.assertIn("grid-template-columns:minmax(0, 1fr)", board)
        self.assertEqual(board.count('article class="card published"'), 9)
        self.assertEqual(board.count('width="1280" height="800"'), 9)
        self.assertEqual(board.count('aspect-ratio:1280/800'), 9)
        self.assertIn("contentRect.width / frame.width", board)

    def test_pick_creates_delivery_branch_from_trunk_and_archives_every_take(self):
        picked, other = self.take("vessel"), self.take("ledger")
        chosen = Path(picked["worktree"])
        (chosen / "index.html").write_text("<h1>Vessel</h1>\n")
        self.git("commit", "-qam", "First take commit", cwd=chosen)
        (chosen / "material.css").write_text("body { color: navy; }\n")
        self.git("add", "material.css", cwd=chosen)
        self.git("commit", "-qm", "Second take commit", cwd=chosen)
        tip = self.git("rev-parse", "HEAD", cwd=chosen)
        outcome = self.pick(picked, "feat/delivery")
        self.assertEqual(outcome["into"], "feat/delivery")
        self.assertEqual(outcome["commit"], self.git("rev-parse", "feat/delivery"))
        self.assertEqual(self.git("rev-list", "--parents", "-1", "feat/delivery"), f"{outcome['commit']} {self.base}")
        self.assertEqual(self.git("rev-parse", "feat/delivery^{tree}"), self.git("rev-parse", f"{tip}^{{tree}}"))
        for take, expected in [(picked, tip), (other, self.base)]:
            tag = f"mb-archive/{self.round}/{take['id']}"
            self.assertEqual(self.git("rev-parse", tag + "^{commit}"), expected)
            self.assertFalse(Path(take["worktree"]).exists())
        self.assertEqual(self.git("worktree", "list", "--porcelain").count("worktree "), 1)
        self.assert_main_unchanged()

    def test_pick_into_existing_branch_keeps_its_commits(self):
        delivery = self.root / "delivery"
        self.git("worktree", "add", "-qb", "feat/delivery", str(delivery))
        (delivery / "brief.md").write_text("# Delivery brief\n")
        self.git("add", "brief.md", cwd=delivery)
        self.git("commit", "-qm", "Keep delivery changes", cwd=delivery)
        delivery_base = self.git("rev-parse", "HEAD", cwd=delivery)
        self.git("worktree", "remove", str(delivery))
        take = self.take("orbit")
        (Path(take["worktree"]) / "index.html").write_text("<h1>Orbit</h1>\n")
        outcome = self.pick(take, "feat/delivery")
        self.assertEqual(self.git("rev-parse", outcome["commit"] + "^"), delivery_base)
        self.assertEqual(self.git("show", "feat/delivery:brief.md"), "# Delivery brief")
        self.assertEqual(self.git("show", "feat/delivery:index.html"), "<h1>Orbit</h1>")
        self.assert_main_unchanged()

    def test_pick_rejects_dirty_delivery_and_rolls_back_conflict(self):
        delivery = self.root / "delivery"
        self.git("worktree", "add", "-qb", "feat/delivery", str(delivery))
        take = self.take("orbit")
        (Path(take["worktree"]) / "index.html").write_text("<h1>Orbit</h1>\n")
        self.git("branch", "develop")
        self.mb("init", "--trunk", "develop")
        self.assertIn("outside main", self.pick(take, "main", status=2)["error"])
        (delivery / "index.html").write_text("<h1>Delivery</h1>\n")
        self.assertIn("uncommitted", self.pick(take, "feat/delivery", status=2)["error"])
        self.git("commit", "-qam", "Delivery changes", cwd=delivery)
        delivery_head = self.git("rev-parse", "HEAD", cwd=delivery)
        self.assertIn("resolve", self.pick(take, "feat/delivery", status=2)["hint"])
        self.assertEqual(self.git("status", "--porcelain", cwd=delivery), "")
        self.assertEqual(self.git("rev-parse", "HEAD", cwd=delivery), delivery_head)
        self.assertEqual(self.git("tag", "--list", "mb-archive/*"), "")
        self.assertTrue(Path(take["worktree"]).is_dir())
        self.assert_main_unchanged()

    def test_concurrent_publishes_serialize_shared_build_output(self):
        shared = self.root / "shared-build"
        program = (
            "from pathlib import Path; import sys, time; "
            "shared = Path(sys.argv[1]); shared.mkdir(); "
            "time.sleep(0.15); shared.rmdir()"
        )
        command = shlex.join([sys.executable, "-c", program, str(shared)])
        self.mb("init", "--build", command)
        takes = [self.take(name) for name in ("first", "second")]
        self.addCleanup(self.mb, "canvas", "stop")
        processes = [
            subprocess.Popen(
                [sys.executable, str(MB), "publish", f"{self.round}/{take['id']}"],
                cwd=self.repo, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            )
            for take in takes
        ]
        results = [process.communicate(timeout=15) for process in processes]
        for process, (out, err) in zip(processes, results):
            self.assertEqual(process.returncode, 0, out + err)
            self.assertTrue(json.loads(out)["ok"])
        self.assertFalse(shared.exists())


if __name__ == "__main__":
    unittest.main()
