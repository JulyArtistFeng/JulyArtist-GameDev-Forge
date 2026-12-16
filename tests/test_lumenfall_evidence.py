import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from scripts.lumenfall_evidence import ASSETS, ROUTES, bundle, check_routes, save
from scripts.verify_task_evidence import verify


class LumenfallTests(unittest.TestCase):
    def setUp(self):
        self.specs = [{"title": title, "tests": [
            dict(projectName=project, status="expected", expectedStatus="passed",
                 results=[{"status": "passed"}])]} for project, title in ROUTES.values()]
        self.report = dict(errors=[], stats=dict(unexpected=0, flaky=0, startTime="2026-01-01T00:00:00Z"),
                           suites=[dict(file="lumenfall.spec.js", specs=self.specs)])

    def test_replay(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ASSETS:
                (root / name).write_text(name)
            save(root / "playwright.json", self.report)
            bundle(root, root, "a" * 40)
            with ZipFile(root / "lumenfall.zip") as archive:
                self.assertEqual(archive.namelist(), list(ASSETS))
            ledger = json.loads((root / "ledger.json").read_bytes())
            self.assertEqual(len(ledger["criteria"]), 3)
            (root / "playwright.json").write_bytes(b"{}")
            result = verify((root / "task.json").read_bytes(), root, ledger["commit"], ledger["build_sha256"])
            self.assertEqual(result["result"], "BLOCKED")

    def test_required_skip(self):
        self.specs[0]["tests"][0]["results"][0]["status"] = "skipped"
        with self.assertRaises(ValueError):
            check_routes(self.report)

    def test_wrong_viewport(self):
        self.specs[-1]["tests"][0]["projectName"] = "desktop-chromium"
        with self.assertRaises(ValueError):
            check_routes(self.report)

    def test_retry(self):
        self.specs[0]["tests"][0]["results"].insert(0, {"status": "failed"})
        with self.assertRaises(ValueError):
            check_routes(self.report)

    def test_duplicate(self):
        self.specs.append(self.specs[0])
        with self.assertRaises(ValueError):
            check_routes(self.report)
