import copy, json, unittest
from pathlib import Path
from scripts.validate_creative_review import validate

ROOT=Path(__file__).resolve().parents[1]
BASE=json.loads((ROOT/"examples/creative-quality-review.json").read_text(encoding="utf-8"))

class CreativeReviewTests(unittest.TestCase):
    def test_example_valid(self):
        result=validate(copy.deepcopy(BASE))
        self.assertEqual(result["result"],"PASS")
        self.assertEqual(result["dimensions"],7)
        self.assertEqual(result["proposals"],1)
    def test_concept_review_cannot_claim_build(self):
        data=copy.deepcopy(BASE); data["mode"]="concept_review"
        with self.assertRaises(ValueError): validate(data)
    def test_slice_review_requires_exact_build(self):
        data=copy.deepcopy(BASE); data["build"]=None
        with self.assertRaises(ValueError): validate(data)
    def test_duplicate_dimensions_rejected(self):
        data=copy.deepcopy(BASE); data["dimensions"].append(copy.deepcopy(data["dimensions"][0]))
        with self.assertRaises(ValueError): validate(data)
    def test_build_review_requires_evidence(self):
        data=copy.deepcopy(BASE); data["dimensions"][0]["evidence_refs"]=[]
        with self.assertRaises(ValueError): validate(data)
    def test_more_than_three_proposals_rejected(self):
        data=copy.deepcopy(BASE); data["proposals"]*=4
        with self.assertRaises(ValueError): validate(data)
    def test_ready_cannot_hide_severe_score_or_proposals(self):
        data=copy.deepcopy(BASE); data["verdict"]="ready_for_next_gate"
        with self.assertRaises(ValueError): validate(data)
    def test_ready_requires_complete_scorecard(self):
        data=copy.deepcopy(BASE); data["verdict"]="ready_for_next_gate"; data["proposals"]=[]
        data["dimensions"]=[d for d in data["dimensions"] if d["id"]!="restraint"]
        with self.assertRaises(ValueError): validate(data)
    def test_blocked_requires_limitations(self):
        data=copy.deepcopy(BASE); data["verdict"]="blocked"; data["limitations"]=[]
        with self.assertRaises(ValueError): validate(data)
    def test_extra_fields_rejected(self):
        data=copy.deepcopy(BASE); data["unreviewed"]="pass"
        with self.assertRaises(ValueError): validate(data)

if __name__=="__main__": unittest.main()
