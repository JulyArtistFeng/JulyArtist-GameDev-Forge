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

    def prepare_pair(self):
        from scripts.lumenfall_recheck import record
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.before = Path(temp.name) / "old"
        self.after = Path(temp.name) / "new"
        self.before.mkdir()
        self.after.mkdir()
        test = self.specs[1]["tests"][0]
        test.update(status="unexpected", results=[{"status": "failed", "attachments": [{"name": "trace"}]}])
        self.report["stats"]["unexpected"] = 1
        save(self.before / "playwright.json", self.report)
        record(self.before, "a" * 40, "c" * 64, 1)
        test.update(status="expected", results=[{"status": "passed"}])
        self.report["stats"].update(unexpected=0, startTime="2026-01-02T00:00:00Z")
        for name in ASSETS:
            (self.after / name).write_text(name)
        save(self.after / "playwright.json", self.report)
        record(self.after, "b" * 40, "c" * 64, 0)
        bundle(self.after, self.after, "b" * 40)

    def test_recovery(self):
        from scripts.lumenfall_recheck import compare
        self.prepare_pair()
        self.assertEqual(compare(self.before, self.after)["routes"], ["desktop-pause"])

    def test_changed_suite_or_same_commit(self):
        from scripts.lumenfall_recheck import compare, record
        self.prepare_pair()
        for commit, suite in (("a", "c"), ("b", "d")):
            record(self.after, commit * 40, suite * 64, 0)
            with self.assertRaises(ValueError):
                compare(self.before, self.after)

    def test_tampered_bundle(self):
        from scripts.lumenfall_recheck import compare
        self.prepare_pair()
        (self.after / "lumenfall.zip").write_bytes(b"changed")
        with self.assertRaises(ValueError):
            compare(self.before, self.after)

    def test_tampered_failure(self):
        from scripts.lumenfall_recheck import compare
        self.prepare_pair()
        save(self.before / "playwright.json", self.report)
        with self.assertRaises(ValueError):
            compare(self.before, self.after)

    def test_exclusions_and_retry(self):
        from scripts.lumenfall_recheck import diagnose
        self.specs[0]["tests"][0]["results"].insert(0, {"status": "timedOut"})
        self.specs[1]["tests"][0]["results"] = [{"status": "skipped"}]
        self.specs.pop()
        rows = diagnose(self.report)
        self.assertEqual([row["status"] for row in rows.values()], ["retry", "excluded", "missing"])

    def test_nonzero_runner_preserved(self):
        from unittest.mock import patch
        from scripts import lumenfall_recheck as runner
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("tests/browser/lumenfall.spec.js", "playwright.config.js", "package.json"):
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(name)
            output = root / "test-results/evidence"

            def failed_run(command):
                output.mkdir(parents=True)
                save(output / "playwright.json", self.report)
                return 7

            with patch.dict(runner.os.environ, GITHUB_ACTIONS="true", GITHUB_SHA="a" * 40), \
                 patch.object(runner.subprocess, "call", side_effect=failed_run), \
                 patch.object(runner, "package_run") as package:
                self.assertEqual(runner.run_browser([], root), 7)
                package.assert_not_called()
            self.assertTrue((output / "diagnosis.json").is_file())
