import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.audit_adapters import audit

ROOT = Path(__file__).resolve().parents[1]


class AdapterAuditTests(unittest.TestCase):
    def test_current_adapter_is_fixture_verified_but_not_full_project_verified(self):
        result = audit(ROOT)
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(result["adapters"], 1)
        self.assertTrue(result["items"][0]["fixture_runtime_verified"])
        self.assertFalse(result["items"][0]["runtime_verified"])
        self.assertEqual(result["items"][0]["verified_versions"], ["4.7.2.stable.official.ed1daf0bf"])
        self.assertEqual(set(result["items"][0]["verified_platforms"]), {"ubuntu-latest", "windows-latest"})

    def test_missing_adapter_guide_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(ROOT / "adapters", root / "adapters")
            (root / "adapters/godot/ADAPTER.md").unlink()
            with self.assertRaisesRegex(ValueError, "ADAPTER.md"):
                audit(root)

    def test_runtime_status_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(ROOT / "adapters", root / "adapters")
            path = root / "adapters/godot/adapter.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["runtime_verified"] = True
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "status mismatch"):
                audit(root)

    def test_invalid_fixture_commit_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(ROOT / "adapters", root / "adapters")
            path = root / "adapters/godot/adapter.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["fixture_verified_commit"] = "main"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "40-character SHA"):
                audit(root)

    def test_missing_fixture_evidence_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(ROOT / "adapters", root / "adapters")
            path = root / "adapters/godot/adapter.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["fixture_evidence"] = None
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "fixture evidence URL"):
                audit(root)

    def test_missing_official_references_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(ROOT / "adapters", root / "adapters")
            path = root / "adapters/godot/adapter.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["official_references"] = []
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "official HTTPS"):
                audit(root)


if __name__ == "__main__":
    unittest.main()
