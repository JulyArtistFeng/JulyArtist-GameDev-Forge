import copy,json,unittest,hashlib,tempfile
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
    def test_source_root_verifies_actual_file_hashes(self):
        data=copy.deepcopy(BASE)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            for index,source in enumerate(data["sources"]):
                path=root/source["path"]; path.parent.mkdir(parents=True,exist_ok=True)
                payload=("source-" + str(index)).encode("utf-8"); path.write_bytes(payload)
                source["sha256"]=hashlib.sha256(payload).hexdigest()
            result=validate(data,source_root=root)
            self.assertEqual(result["source_verification"]["status"],"VERIFIED")
            self.assertEqual(result["source_verification"]["files_verified"],3)
    def test_source_hash_mismatch_fails_closed(self):
        data=copy.deepcopy(BASE)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            for index,source in enumerate(data["sources"]):
                path=root/source["path"]; path.parent.mkdir(parents=True,exist_ok=True)
                payload=("source-" + str(index)).encode("utf-8"); path.write_bytes(payload)
                source["sha256"]=hashlib.sha256(payload).hexdigest()
            data["sources"][0]["sha256"]="0"*64
            with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"): validate(data,source_root=root)
    def test_missing_source_file_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError): validate(copy.deepcopy(BASE),source_root=directory)
    def test_source_symlink_cannot_escape_root(self):
        data=copy.deepcopy(BASE)
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root=Path(directory); external=Path(outside)/"outside.json"; external.write_text("outside",encoding="utf-8")
            link=root/data["sources"][0]["path"]; link.parent.mkdir(parents=True,exist_ok=True)
            try: link.symlink_to(external)
            except (OSError,NotImplementedError): self.skipTest("symlink creation unavailable")
            with self.assertRaisesRegex(ValueError,"escapes source root"): validate(data,source_root=root)

if __name__=="__main__": unittest.main()
