from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.coordinate import baseline, coordinate


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "repo"
        self.root.mkdir()
        self.out = self.root.parent / "session"
        self.git("init", "-q")
        (self.root/"rules").write_bytes(b"rules")
        (self.root/"map").write_bytes(b"before")
        (self.root/"private").write_bytes(b"omitted")
        self.git("add", ".")
        self.git("commit", "-qm", "base")
        self.order = dict(base=baseline(self.root), workers={
            "art": dict(read=["rules"], write=["map"]),
            "audio": dict(read=["rules"], write=["tone"])})
        self.art = self.out/"workers"/"art"

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=a@example.invalid",
                        *args], cwd=self.root, check=True)

    def step(self, action):
        return coordinate(action, self.root, self.order, self.out)

    def ready(self):
        self.step("prepare")
        (self.art/"map").write_bytes(b"updated")
        (self.out/"workers"/"audio"/"tone").write_bytes(b"new")

    def test_scoped(self):
        self.ready()
        self.assertEqual({p.name for p in self.art.iterdir()}, {"rules", "map"})
        receipt = self.step("collect")
        self.assertEqual(self.step("verify"), receipt)
        self.assertEqual(receipt["review"], "not_assessed")
        self.assertEqual((self.root/"map").read_bytes(), b"before")
        self.assertEqual((self.out/"review"/"tone").read_bytes(), b"new")
        self.assertFalse((self.out/"review"/"private").exists())

    def test_review_drift(self):
        self.ready()
        self.step("collect")
        (self.out/"review"/"map").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            self.step("verify")

    def test_conflicting_names(self):
        for path in ["map", "MAP", "../x", "C:/foo", "aux.txt", "map/data", ".git/config"]:
            self.order["workers"]["audio"]["write"] = [path]
            with self.assertRaises(ValueError):
                self.step("prepare")
            self.assertFalse(self.out.exists())

    def test_modified_input(self):
        self.ready()
        (self.art/"rules").write_bytes(b"new")
        with self.assertRaisesRegex(ValueError, "read-only"):
            self.step("collect")

    def test_extra(self):
        self.ready()
        (self.art/"extra").touch()
        with self.assertRaisesRegex(ValueError, "unexpected"):
            self.step("collect")

    def test_unfinished(self):
        self.step("prepare")
        with self.assertRaises(ValueError):
            self.step("collect")

    def test_dirty(self):
        self.ready()
        (self.root/"new").touch()
        with self.assertRaisesRegex(ValueError, "clean"):
            self.step("collect")

    def test_moved(self):
        self.ready()
        self.git("commit", "--allow-empty", "-qm", "advance")
        with self.assertRaisesRegex(ValueError, "moved"):
            self.step("collect")

    def test_late_edit(self):
        self.ready()
        self.step("collect")
        (self.art/"map").write_bytes(b"newer")
        with self.assertRaises(ValueError):
            self.step("verify")
