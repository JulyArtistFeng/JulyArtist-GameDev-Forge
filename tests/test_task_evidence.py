import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.verify_task_evidence import verify

ROOT = Path(__file__).resolve().parents[1]


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.task = json.loads((ROOT / "examples/dev-task.json").read_bytes())
        self.commit = "a" * 40
        build = self.write("game.bin", b"sample build")
        self.build = build["sha256"]
        revision = self.write("revision.json", json.dumps({
            "commit": self.commit, "build_sha256": self.build}).encode())
        self.item = dict(self.write("run.log", b"movement passed"), id="run", kind="runtime",
                         result="pass", method="fixture", observed_at="2026-01-01T00:00:00Z",
                         inputs=[build, revision])
        self.task["acceptance"][0]["evidence_ids"] = ["run"]
        self.task["evidence"] = [self.item]
        self.task["status"] = "implemented"

    def write(self, name, data):
        (self.root / name).write_bytes(data)
        return {"path": name, "sha256": hashlib.sha256(data).hexdigest()}

    def check(self, expected="BLOCKED"):
        report = verify(json.dumps(self.task).encode(), self.root, self.commit, self.build)
        self.assertEqual(report["result"], expected, report)

    def test_valid(self):
        self.check("PASS")

    def test_tamper(self):
        for name in ("run.log", "game.bin", "revision.json"):
            with self.subTest(name=name):
                path = self.root / name
                old = path.read_bytes()
                path.write_bytes(old + b" ")
                self.check()
                path.write_bytes(old)

    def test_wrong_commit(self):
        self.commit = "b" * 40
        self.check()

    def test_wrong_build(self):
        self.build = "c" * 64
        self.check()

    def test_missing_binding(self):
        self.item["inputs"].pop()
        self.check()

    def test_empty_or_missing_artifact(self):
        self.item.update(self.write("run.log", b""))
        self.check()
        (self.root / "run.log").unlink()
        self.check()

    def test_nonpass(self):
        for result in ("blocked", "fail", "not_assessed"):
            self.item["result"] = result
            self.check()

    def test_uncovered(self):
        self.task["acceptance"][0]["evidence_ids"] = []
        self.check()

    def test_traversal(self):
        self.item["path"] = "../run.log"
        with self.assertRaises(ValueError):
            self.check()

    def test_link(self):
        try:
            (self.root / "alias").symlink_to(self.root, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        self.item["path"] = "alias/run.log"
        self.check()

    def test_cli(self):
        path = self.root / "task.json"
        path.write_text(json.dumps(self.task), encoding="utf-8")
        command = [sys.executable, "-E", str(ROOT / "scripts/verify_task_evidence.py"),
                   str(path), str(self.root), "--commit", self.commit, "--build-sha256", self.build]
        for code, result in enumerate(("PASS", "BLOCKED", "INVALID")):
            process = subprocess.run(command, capture_output=True)
            self.assertEqual(process.returncode, code, process.stderr)
            self.assertEqual(json.loads(process.stdout)["result"], result)
            if code == 0:
                (self.root / "run.log").unlink()
            else:
                path.write_bytes(b'{"a":1,"a":2}')

    def test_baseline_cli(self):
        process = subprocess.run([sys.executable, "-E", str(ROOT / "scripts/audit_project_baseline.py"),
                                  str(self.root)], capture_output=True, check=True)
        self.assertIn("verdict", json.loads(process.stdout)["safety"])
