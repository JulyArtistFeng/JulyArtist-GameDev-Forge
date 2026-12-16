import copy
import json
import unittest
from pathlib import Path

from scripts.validate_host_capabilities import validate

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "examples/host-capabilities.json").read_text(encoding="utf-8"))


class HostCapabilityTests(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(validate(copy.deepcopy(BASE))["result"], "PASS")

    def test_available_requires_discovered_tool_or_provider(self):
        doc = copy.deepcopy(BASE)
        doc["capabilities"][0]["status"] = "available"
        with self.assertRaises(ValueError):
            validate(doc)

    def test_runtime_verified_requires_evidence(self):
        doc = copy.deepcopy(BASE)
        doc["capabilities"][0].update(status="available", tool_name="engine.run", verification="runtime_verified")
        with self.assertRaises(ValueError):
            validate(doc)

    def test_duplicate_ids_rejected(self):
        doc = copy.deepcopy(BASE)
        doc["capabilities"].append(copy.deepcopy(doc["capabilities"][0]))
        with self.assertRaises(ValueError):
            validate(doc)

    def test_external_data_flow_requires_explanation(self):
        doc = copy.deepcopy(BASE)
        doc["capabilities"][0]["data_handling"] = {"class":"external_required","notes":""}
        with self.assertRaises(ValueError):
            validate(doc)

    def test_unknown_secret_field_rejected(self):
        doc = copy.deepcopy(BASE)
        doc["capabilities"][0]["api_key"] = "never-store-this"
        with self.assertRaises(ValueError):
            validate(doc)


if __name__ == "__main__":
    unittest.main()
