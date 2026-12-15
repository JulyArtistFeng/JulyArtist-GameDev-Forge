import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "godot-4.7.2"


class GodotFixtureContractTests(unittest.TestCase):
    def test_fixture_has_a_godot_project_marker_and_main_scene(self):
        project = (FIXTURE / "project.godot").read_text(encoding="utf-8")
        self.assertIn('config/features=PackedStringArray("4.7", "GL Compatibility")', project)
        self.assertIn('run/main_scene="res://main.tscn"', project)
        self.assertTrue((FIXTURE / "main.tscn").is_file())

    def test_main_scene_and_script_smoke_markers_are_wired(self):
        scene = (FIXTURE / "main.tscn").read_text(encoding="utf-8")
        main_script = (FIXTURE / "main.gd").read_text(encoding="utf-8")
        smoke_script = (FIXTURE / "smoke.gd").read_text(encoding="utf-8")
        self.assertIn('path="res://main.gd"', scene)
        self.assertIn("GODOT_ADAPTER_MAIN_SCENE_PASS", main_script)
        self.assertIn("extends SceneTree", smoke_script)
        self.assertIn("GODOT_ADAPTER_SCRIPT_PASS", smoke_script)


if __name__ == "__main__":
    unittest.main()
