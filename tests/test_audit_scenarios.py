import copy
import json
import unittest
from pathlib import Path
from scripts.audit_scenarios import audit_cases

ROOT=Path(__file__).resolve().parents[1]
BASE=json.loads((ROOT/"evals/routing-cases.json").read_text(encoding="utf-8"))

class RoutingScenarioTests(unittest.TestCase):
    def test_all_skills_have_positive_and_negative_cases(self):
        result=audit_cases(copy.deepcopy(BASE))
        self.assertEqual(result["result"],"PASS")
        self.assertEqual(result["cases"],14)
        self.assertEqual(result["skills_covered"],7)

    def test_missing_negative_case_is_rejected(self):
        data=copy.deepcopy(BASE)
        data["cases"]=[c for c in data["cases"] if c["id"]!="audit-write-gdd"]
        with self.assertRaises(ValueError): audit_cases(data)

    def test_unknown_skill_is_rejected(self):
        data=copy.deepcopy(BASE)
        data["cases"][0]["skill"]="imaginary-skill"
        with self.assertRaises(ValueError): audit_cases(data)

    def test_duplicate_case_id_is_rejected(self):
        data=copy.deepcopy(BASE)
        data["cases"].append(copy.deepcopy(data["cases"][0]))
        with self.assertRaises(ValueError): audit_cases(data)

if __name__=="__main__":
    unittest.main()
