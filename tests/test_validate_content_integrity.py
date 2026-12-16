import copy,json,unittest
from pathlib import Path
from scripts.validate_content_integrity import validate
ROOT=Path(__file__).resolve().parents[1]
BASE=json.loads((ROOT/"examples/content-integrity-input.json").read_text(encoding="utf-8"))
class ContentIntegrityTests(unittest.TestCase):
    def test_example_passes(self):
        result=validate(copy.deepcopy(BASE)); self.assertEqual(result["result"],"PASS"); self.assertEqual(result["counts"]["entities"],3)
    def test_duplicate_entity_id_rejected(self):
        data=copy.deepcopy(BASE); data["entities"].append(copy.deepcopy(data["entities"][0]))
        with self.assertRaises(ValueError): validate(data)
    def test_missing_required_reference_fails(self):
        data=copy.deepcopy(BASE); data["references"][0]["to_id"]="missing"
        self.assertEqual(validate(data)["result"],"FAIL")
    def test_optional_missing_reference_is_warning(self):
        data=copy.deepcopy(BASE); data["references"][0]["required"]=False; data["references"][0]["to_id"]="missing"
        result=validate(data); self.assertEqual(result["result"],"PASS"); self.assertEqual(result["warnings"],1)
    def test_declared_dependency_cycle_fails(self):
        data=copy.deepcopy(BASE); data["acyclic_relations"]=["requires_quest"]
        data["references"].append({"from_kind":"quest","from_id":"quest.harbor_intro","relation":"requires_quest","to_kind":"quest","to_id":"quest.harbor_intro","required":True})
        result=validate(data); self.assertEqual(result["result"],"FAIL"); self.assertEqual(result["findings"][0]["code"],"dependency_cycle")
    def test_locale_key_drift_fails(self):
        data=copy.deepcopy(BASE); data["locales"][1]["keys"].append("missing.translation")
        self.assertEqual(validate(data)["result"],"FAIL")
    def test_missing_asset_fails(self):
        data=copy.deepcopy(BASE); data["asset_refs"][0]["asset_id"]="unknown.asset"
        self.assertEqual(validate(data)["result"],"FAIL")
    def test_missing_source_rejected(self):
        data=copy.deepcopy(BASE); data["entities"][0]["source"]="not-listed.json"
        with self.assertRaises(ValueError): validate(data)
    def test_undeclared_relation_cycles_are_not_assumed(self):
        data=copy.deepcopy(BASE); data["references"].append({"from_kind":"quest","from_id":"quest.harbor_intro","relation":"soft_link","to_kind":"quest","to_id":"quest.harbor_intro","required":True})
        self.assertEqual(validate(data)["result"],"PASS")
    def test_path_traversal_rejected(self):
        data=copy.deepcopy(BASE); data["sources"][0]["path"]="../outside.json"
        with self.assertRaises(ValueError): validate(data)
if __name__=="__main__": unittest.main()
