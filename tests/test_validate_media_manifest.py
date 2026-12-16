import copy, hashlib, json, tempfile, unittest
from pathlib import Path
from scripts.validate_media_manifest import validate
ROOT=Path(__file__).resolve().parents[1]
def example(name): return json.loads((ROOT/"examples"/name).read_text(encoding="utf-8"))
class MediaManifestTests(unittest.TestCase):
    def test_candidate_examples_pass(self):
        self.assertEqual(validate(example("game-art-manifest.json"))["result"],"PASS")
        self.assertEqual(validate(example("game-audio-manifest.json"))["result"],"PASS")
    def test_duplicate_ids_rejected(self):
        d=example("game-art-manifest.json"); d["assets"].append(copy.deepcopy(d["assets"][0]))
        with self.assertRaises(ValueError): validate(d)
    def test_path_traversal_rejected(self):
        d=example("game-art-manifest.json"); d["assets"][0]["path"]="../escape.png"
        with self.assertRaises(ValueError): validate(d)
    def test_placeholder_cannot_be_approved(self):
        d=example("game-art-manifest.json"); a=d["assets"][0]
        a.update(sha256="a"*64,production_state="approved",visual_review="pass",license={"status":"original_work","basis":"original"},ai_disclosure="disclosed",placeholder=True)
        with self.assertRaises(ValueError): validate(d)
    def test_approved_art_requires_review_hash_and_rights(self):
        d=example("game-art-manifest.json"); a=d["assets"][0]
        a.update(production_state="approved",license={"status":"original_work","basis":"original"},ai_disclosure="disclosed")
        with self.assertRaises(ValueError): validate(d)
    def test_approved_audio_requires_mix_and_playback(self):
        d=example("game-audio-manifest.json"); a=d["assets"][0]
        a.update(sha256="b"*64,production_state="approved",license={"status":"original_work","basis":"original"},ai_disclosure="disclosed",playback_review="pass",mix_review="not_assessed")
        with self.assertRaises(ValueError): validate(d)
    def test_file_hash_is_checked(self):
        d=example("game-art-manifest.json")
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); raw=b"asset-data"; (root/"hero.png").write_bytes(raw)
            d["assets"][0].update(path="hero.png",sha256=hashlib.sha256(raw).hexdigest())
            self.assertTrue(validate(d,root/"manifest.json",True)["file_hashes_checked"])
if __name__=="__main__": unittest.main()
