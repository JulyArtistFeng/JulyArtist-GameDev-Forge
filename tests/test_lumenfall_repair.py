from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

from scripts.lumenfall_repair import candidates, repair


class RepairTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name) / "trial"
        self.good = "old\nunchanged\ncorrect\n"
        self.bad = "new\nunchanged\nbroken\n"

    def test_preserves_other_edit(self):
        plan = repair(self.good, self.bad, self.out,
                      lambda src, path: ["pause"] if "broken" in src else [])
        self.assertEqual(plan["result"], "RECHECK_PASSED")
        self.assertEqual((self.out / "game.js").read_bytes(), b"new\nunchanged\ncorrect\n")

    def test_blocks_ambiguous_and_unstable_changes(self):
        fail = ["pause"]
        for outcomes in ([fail, [], [], []], [fail, [], fail, fail], [fail, [], [], fail, fail],
                         [fail, fail], [[]]):
            with self.subTest(outcomes=outcomes), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "result"
                with self.assertRaises(ValueError):
                    repair(self.good, self.bad, out, Mock(side_effect=outcomes))
                self.assertFalse((out / "candidate.patch").exists())

    def test_limits(self):
        for good, bad in [("x", "x"), ("x\ny\n" * 6, "a\ny\n" * 6)]:
            with self.assertRaises(ValueError):
                list(candidates(good, bad))

    def test_preserves_existing_output(self):
        self.out.mkdir()
        with self.assertRaises(FileExistsError):
            repair(self.good, self.bad, self.out, Mock())
