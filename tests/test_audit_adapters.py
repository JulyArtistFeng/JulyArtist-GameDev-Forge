import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.audit_adapters import audit

ROOT = Path(__file__).resolve().parents[1]


class AdapterAuditTests(unittest.TestCase):
    def test_current_adapter_is_honestly_marked_not_runtime_verified(self):
        result = audit(ROOT)
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(result["adapters"], 1)
        self.assertFalse(result["items"][0]["runtime_verified"])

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
