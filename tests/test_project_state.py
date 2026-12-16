import copy
import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_project_state import validate
from scripts.init_project import initialize

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "examples/project-state.json").read_text(encoding="utf-8"))


class ProjectStateTests(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(validate(copy.deepcopy(BASE))["result"], "PASS")

    def test_duplicate_gate_rejected(self):
        doc = copy.deepcopy(BASE)
        doc["gates"].append(copy.deepcopy(doc["gates"][0]))
        with self.assertRaises(ValueError):
            validate(doc)

    def test_pass_requires_evidence_and_approver(self):
        doc = copy.deepcopy(BASE)
        doc["gates"][0]["status"] = "pass"
        with self.assertRaises(ValueError):
            validate(doc)

    def test_content_scale_requires_all_production_gates(self):
        doc = copy.deepcopy(BASE)
        gate = {item["id"]: item for item in doc["gates"]}
        gate["content-scale"].update(status="pass", evidence_refs=["evidence/content-scale.json"], decision_by="owner")
        with self.assertRaises(ValueError):
            validate(doc)

    def test_release_requires_all_previous_gates(self):
        doc = copy.deepcopy(BASE)
        gate = {item["id"]: item for item in doc["gates"]}
        gate["release"].update(status="pass", evidence_refs=["evidence/release.json"], decision_by="owner")
        with self.assertRaises(ValueError):
            validate(doc)

    def test_path_traversal_rejected(self):
        doc = copy.deepcopy(BASE)
        doc["references"]["evidence_root"] = "../outside"
        with self.assertRaises(ValueError):
            validate(doc)

    def test_approved_engine_requires_exact_version(self):
        doc = copy.deepcopy(BASE)
        doc["engine"] = {"status":"approved","name":"Godot","version":None}
        with self.assertRaises(ValueError):
            validate(doc)

    def test_task_cannot_be_in_multiple_states(self):
        doc = copy.deepcopy(BASE)
        doc["work"]["active_task_ids"] = ["task-one"]
        doc["work"]["completed_task_ids"] = ["task-one"]
        with self.assertRaises(ValueError):
            validate(doc)

    def test_dry_run_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = initialize(tmp, "sample-game", "Sample Game", now="2026-12-16T00:00:00Z")
            self.assertFalse(result["written"])
            self.assertFalse(result["path"].exists())

    def test_apply_creates_state_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = initialize(tmp, "sample-game", "Sample Game", apply=True, now="2026-12-16T00:00:00Z")
            self.assertTrue(result["path"].is_file())
            self.assertEqual(validate(json.loads(result["path"].read_text(encoding="utf-8")))["result"], "PASS")
            with self.assertRaises(FileExistsError):
                initialize(tmp, "sample-game", "Sample Game", apply=True, now="2026-12-16T00:00:00Z")

    def test_gdd_handoff_requires_manifest_and_unit_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                initialize(tmp, "sample-game", "Sample Game", design_format="gdd-handoff/1",
                           design_revision="r1", now="2026-12-16T00:00:00Z")


if __name__ == "__main__":
    unittest.main()
