import copy, json, unittest
from pathlib import Path
from scripts.audit_scenarios import audit_cases
from scripts.audit_skills import audit

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "evals/routing-cases.json").read_text(encoding="utf-8"))


class RoutingScenarioTests(unittest.TestCase):
    def test_all_skills_have_both_polarities(self):
        result = audit_cases(copy.deepcopy(BASE))
        self.assertEqual(result["result"], "PASS")
        # Static routing coverage is validated against the installed Skill set,
        # not a manually maintained total that drifts as specialists are added.
        self.assertEqual(result["cases"], len(BASE["cases"]))
        self.assertEqual(result["skills_covered"], len(audit(ROOT)["names"]) - 1)

    def test_host_capability_router_has_positive_and_negative_cases(self):
        cases = [case for case in BASE["cases"] if case["skill"] == "host-capability-routing"]
        self.assertEqual({case["polarity"] for case in cases}, {"positive", "negative"})
        self.assertEqual(len(cases), 2)

    def test_missing_negative_rejected(self):
        data = copy.deepcopy(BASE)
        data["cases"] = [case for case in data["cases"] if case["id"] != "audit-write-gdd"]
        with self.assertRaises(ValueError):
            audit_cases(data)

    def test_unknown_skill_rejected(self):
        data = copy.deepcopy(BASE)
        data["cases"][0]["skill"] = "imaginary"
        with self.assertRaises(ValueError):
            audit_cases(data)

    def test_duplicate_id_rejected(self):
        data = copy.deepcopy(BASE)
        data["cases"].append(copy.deepcopy(data["cases"][0]))
        with self.assertRaises(ValueError):
            audit_cases(data)


if __name__ == "__main__":
    unittest.main()
