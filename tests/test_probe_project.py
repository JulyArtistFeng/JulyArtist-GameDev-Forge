import json
import tempfile
import unittest
from pathlib import Path

from scripts.probe_project import probe


class ProjectProbeTests(unittest.TestCase):
    def test_unknown_when_no_engine_marker_exists(self):
        with tempfile.TemporaryDirectory() as temp:
            result = probe(temp)
        self.assertEqual(result["status"], "UNKNOWN")
        self.assertIsNone(result["engine"])
        self.assertFalse(result["mutated_files"])

    def test_godot_feature_string_is_not_misreported_as_exact_version(self):
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / "project.godot").write_text(
                '[application]\nconfig/features=PackedStringArray("4.4", "GL Compatibility")\n',
                encoding="utf-8",
            )
            result = probe(temp)
        self.assertEqual(result["status"], "FOUND")
        self.assertEqual(result["engine"], "godot")
        self.assertIsNone(result["version"])
        self.assertEqual(result["version_status"], "compatibility_hint_only")

    def test_unity_editor_version_is_reported_from_project_pin(self):
        with tempfile.TemporaryDirectory() as temp:
            settings = Path(temp) / "ProjectSettings"
            settings.mkdir()
            (settings / "ProjectVersion.txt").write_text("m_EditorVersion: 6000.0.25f1\n", encoding="utf-8")
            result = probe(temp)
        self.assertEqual(result["engine"], "unity")
        self.assertEqual(result["version"], "6000.0.25f1")
        self.assertEqual(result["version_status"], "project_pinned")

    def test_unreal_association_is_not_claimed_as_exact_version(self):
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / "Demo.uproject").write_text(json.dumps({"EngineAssociation": "{abc-123}"}), encoding="utf-8")
            result = probe(temp)
        self.assertEqual(result["engine"], "unreal")
        self.assertIsNone(result["version"])
        self.assertEqual(result["version_status"], "association_only")

    def test_multiple_engine_markers_fail_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "project.godot").write_text("[application]\n", encoding="utf-8")
            settings = root / "ProjectSettings"
            settings.mkdir()
            (settings / "ProjectVersion.txt").write_text("m_EditorVersion: 6000.0.25f1\n", encoding="utf-8")
            result = probe(root)
        self.assertEqual(result["status"], "CONFLICT")
        self.assertIsNone(result["engine"])

    def test_multiple_unreal_descriptors_fail_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "One.uproject").write_text("{}", encoding="utf-8")
            (root / "Two.uproject").write_text("{}", encoding="utf-8")
            result = probe(root)
        self.assertEqual(result["status"], "CONFLICT")

    def test_non_directory_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            file_path = Path(temp) / "not-a-project"
            file_path.write_text("x", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "directory"):
                probe(file_path)


if __name__ == "__main__":
    unittest.main()
