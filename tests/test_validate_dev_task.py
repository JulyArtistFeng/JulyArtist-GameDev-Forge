import copy
import json
import unittest
from pathlib import Path
from scripts.validate_dev_task import validate

ROOT=Path(__file__).resolve().parents[1]
BASE=json.loads((ROOT/"examples/dev-task.json").read_text(encoding="utf-8"))

class DevTaskTests(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(validate(copy.deepcopy(BASE))["result"], "PASS")

    def test_approved_engine_requires_version(self):
        doc=copy.deepcopy(BASE)
        doc["execution"]["engine"]={"status":"approved","name":"Godot","version":None}
        with self.assertRaises(ValueError): validate(doc)

    def test_path_traversal_rejected(self):
        doc=copy.deepcopy(BASE)
        doc["execution"]["files_in_scope"]=["../outside.gd"]
        with self.assertRaises(ValueError): validate(doc)

    def test_verified_requires_evidence(self):
        doc=copy.deepcopy(BASE)
        doc["status"]="verified"
        with self.assertRaises(ValueError): validate(doc)

    def test_unknown_evidence_reference_rejected(self):
        doc=copy.deepcopy(BASE)
        doc["acceptance"][0]["evidence_ids"]=["missing-proof"]
        with self.assertRaises(ValueError): validate(doc)

    def test_design_authority_is_explicit(self):
        doc=copy.deepcopy(BASE)
        doc["source_design"]["authority"]="implementation-agent"
        with self.assertRaises(ValueError): validate(doc)

    def test_duplicate_step_ids_rejected(self):
        doc=copy.deepcopy(BASE)
        doc["execution"]["steps"].append(copy.deepcopy(doc["execution"]["steps"][0]))
        with self.assertRaises(ValueError): validate(doc)

if __name__ == "__main__":
    unittest.main()
