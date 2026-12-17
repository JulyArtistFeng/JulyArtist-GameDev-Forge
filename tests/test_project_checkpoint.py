import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.project_checkpoint import checkpoint

ROOT = Path(__file__).resolve().parents[1]


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "checkpoint.json"
        self.repo = self.path.parent / "source"
        self.repo.mkdir()
        self.git("init", "-q")
        subprocess.run([sys.executable, "-E", str(ROOT / "scripts/init_project.py"),
                        "--root", str(self.repo), "--name", "Demo", "--project-id", "demo",
                        "--apply"], check=True, stdout=subprocess.PIPE)
        self.git("add", "-f", ".gamedev-forge/project.json")
        self.git("commit", "-qm", "initial")

    def git(self, *args):
        return subprocess.check_output(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                                        *args], cwd=self.repo)

    def test_resume(self):
        first = checkpoint(self.repo, self.path, "save")
        self.assertEqual(first["next_gate"], "intake")
        self.assertEqual(first, checkpoint(self.repo, self.path, "verify"))
        with self.assertRaises(FileExistsError):
            checkpoint(self.repo, self.path, "save")

    def test_preserve_newer_work(self):
        first = checkpoint(self.repo, self.path, "save")
        self.git("commit", "--allow-empty", "-qm", "later")
        newer = self.git("rev-parse", "HEAD")
        with self.assertRaises(ValueError):
            checkpoint(self.repo, self.path, "verify")
        target = self.path.parent / "earlier"
        self.assertEqual(checkpoint(self.repo, self.path, "reopen", target), first)
        self.assertEqual(self.git("rev-parse", "HEAD"), newer)
        self.assertEqual(checkpoint(target, self.path, "verify"), first)

    def test_dirty(self):
        (self.repo / "new.txt").write_text("in progress")
        with self.assertRaises(ValueError):
            checkpoint(self.repo, self.path, "save")
        self.assertFalse(self.path.exists())

    def test_tamper(self):
        record = checkpoint(self.repo, self.path, "save")
        record["next_gate"] = "release"
        self.path.write_text(json.dumps(record))
        with self.assertRaises(ValueError):
            checkpoint(self.repo, self.path, "verify")
