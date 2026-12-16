import copy, json, unittest
from pathlib import Path
from scripts.audit_scenarios import audit_cases
ROOT=Path(__file__).resolve().parents[1]
BASE=json.loads((ROOT/"evals/routing-cases.json").read_text(encoding="utf-8"))
class RoutingScenarioTests(unittest.TestCase):
 def test_all_skills_have_both_polarities(self):
  r=audit_cases(copy.deepcopy(BASE)); self.assertEqual(r["result"],"PASS"); self.assertEqual(r["cases"],32); self.assertEqual(r["skills_covered"],16)
 def test_missing_negative_rejected(self):
  d=copy.deepcopy(BASE); d["cases"]=[c for c in d["cases"] if c["id"]!="audit-write-gdd"]
  with self.assertRaises(ValueError): audit_cases(d)
 def test_unknown_skill_rejected(self):
  d=copy.deepcopy(BASE); d["cases"][0]["skill"]="imaginary"
  with self.assertRaises(ValueError): audit_cases(d)
 def test_duplicate_id_rejected(self):
  d=copy.deepcopy(BASE); d["cases"].append(copy.deepcopy(d["cases"][0]))
  with self.assertRaises(ValueError): audit_cases(d)
if __name__=="__main__": unittest.main()
