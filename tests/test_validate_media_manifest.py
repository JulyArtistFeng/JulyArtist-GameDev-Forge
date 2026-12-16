import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_media_manifest import validate

ROOT = Path(__file__).resolve().parents[1]
ART_SCHEMA = json.loads((ROOT / "schemas" / "game-art-manifest.schema.json").read_text(encoding="utf-8"))
AUDIO_SCHEMA = json.loads((ROOT / "schemas" / "game-audio-manifest.schema.json").read_text(encoding="utf-8"))


def example(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


class MediaManifestTests(unittest.TestCase):
    def test_schemas_allow_asset_keys_and_restrict_nested_metadata(self):
        for schema in (ART_SCHEMA, AUDIO_SCHEMA):
            item = schema["properties"]["assets"]["items"]
            self.assertIn("asset_key", item["properties"])
            self.assertFalse(item["properties"]["source"]["additionalProperties"])
            self.assertFalse(item["properties"]["license"]["additionalProperties"])
            self.assertEqual(item["allOf"][0]["then"]["properties"]["ai_disclosure"]["const"], "disclosed")

    def test_candidate_examples_pass(self):
        self.assertEqual(validate(example("game-art-manifest.json"))["result"], "PASS")
        self.assertEqual(validate(example("game-audio-manifest.json"))["result"], "PASS")

    def test_duplicate_ids_rejected(self):
        data = example("game-art-manifest.json")
        data["assets"].append(copy.deepcopy(data["assets"][0]))
        with self.assertRaises(ValueError):
            validate(data)

    def test_path_traversal_rejected(self):
        data = example("game-art-manifest.json")
        data["assets"][0]["path"] = "../escape.png"
        with self.assertRaises(ValueError):
            validate(data)

    def test_windows_drive_path_rejected(self):
        data = example("game-art-manifest.json")
        data["assets"][0]["path"] = "C:/outside/asset.png"
        with self.assertRaises(ValueError):
            validate(data)

    def test_noncanonical_relative_path_rejected(self):
        data = example("game-art-manifest.json")
        data["assets"][0]["path"] = "./art/hero.png"
        with self.assertRaises(ValueError):
            validate(data)

    def test_reused_procedural_source_accepts_distinct_asset_keys(self):
        data = example("game-audio-manifest.json")
        first = data["assets"][0]
        first["source"] = {"kind": "procedural", "ai_generated": True, "tool": "AI-assisted code"}
        first["asset_key"] = "music.main"
        second = copy.deepcopy(first)
        second.update(id="foley-main", asset_key="sfx.foley", category="sfx", loop=False)
        data["assets"].append(second)
        self.assertEqual(validate(data)["assets"], 2)

    def test_reused_source_requires_unique_asset_keys(self):
        data = example("game-art-manifest.json")
        second = copy.deepcopy(data["assets"][0])
        second["id"] = "hero-alt"
        data["assets"].append(second)
        with self.assertRaises(ValueError):
            validate(data)

    def test_duplicate_path_asset_key_rejected(self):
        data = example("game-art-manifest.json")
        first = data["assets"][0]
        first["asset_key"] = "sprite.hero"
        second = copy.deepcopy(first)
        second["id"] = "hero-alt"
        data["assets"].append(second)
        with self.assertRaises(ValueError):
            validate(data)

    def test_placeholder_cannot_be_approved(self):
        data = example("game-art-manifest.json")
        asset = data["assets"][0]
        asset.update(
            sha256="a" * 64,
            production_state="approved",
            visual_review="pass",
            license={"status": "original_work", "basis": "original"},
            ai_disclosure="disclosed",
            placeholder=True,
        )
        with self.assertRaises(ValueError):
            validate(data)

    def test_approved_art_requires_review_hash_and_rights(self):
        data = example("game-art-manifest.json")
        data["assets"][0].update(
            production_state="approved",
            license={"status": "original_work", "basis": "original"},
            ai_disclosure="disclosed",
        )
        with self.assertRaises(ValueError):
            validate(data)

    def test_ai_generated_approval_requires_disclosure(self):
        data = example("game-art-manifest.json")
        asset = data["assets"][0]
        asset.update(
            sha256="a" * 64,
            production_state="approved",
            visual_review="pass",
            license={"status": "original_work", "basis": "original"},
            ai_disclosure="not_applicable",
            placeholder=False,
        )
        with self.assertRaises(ValueError):
            validate(data)

    def test_approved_audio_requires_mix_and_playback(self):
        data = example("game-audio-manifest.json")
        data["assets"][0].update(
            sha256="b" * 64,
            production_state="approved",
            license={"status": "original_work", "basis": "original"},
            ai_disclosure="disclosed",
            playback_review="pass",
            mix_review="not_assessed",
        )
        with self.assertRaises(ValueError):
            validate(data)

    def test_file_hash_is_checked(self):
        data = example("game-art-manifest.json")
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            raw = b"asset-data"
            (root / "hero.png").write_bytes(raw)
            data["assets"][0].update(
                path="hero.png",
                sha256=hashlib.sha256(raw).hexdigest(),
            )
            self.assertTrue(
                validate(data, root / "manifest.json", True)["file_hashes_checked"]
            )

    def test_symlink_cannot_escape_manifest_directory(self):
        data = example("game-art-manifest.json")
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            outside = root.parent / (root.name + "-outside.png")
            outside.write_bytes(b"outside")
            try:
                (root / "link.png").symlink_to(outside)
            except (OSError, NotImplementedError):
                outside.unlink(missing_ok=True)
                self.skipTest("symlink creation is unavailable on this runner")
            data["assets"][0].update(
                path="link.png",
                sha256=hashlib.sha256(b"outside").hexdigest(),
            )
            try:
                with self.assertRaises(ValueError):
                    validate(data, root / "manifest.json", True)
            finally:
                outside.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
