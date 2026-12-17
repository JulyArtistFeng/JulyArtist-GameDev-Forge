import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts.godot_pack_check import check, sha, snapshot


class ProjectPack(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.root / "repo" / "demo"
        self.project.mkdir(parents=True)
        self.out = self.root / "build"
        self.git("init", "-q", "..")
        (self.project / "project.godot").write_text(
            'config_version=5\n[application]\nconfig/name="BuildCheck"\n'
            'run/main_scene="res://main.tscn"\n[rendering]\nrenderer/rendering_method="gl_compatibility"\n')
        (self.project / "main.tscn").write_text(
            '[gd_scene load_steps=2 format=3]\n[ext_resource path="res://main.gd" type="Script" id="1"]\n'
            '[node name="Smoke" type="Node"]\nscript = ExtResource("1")\n')
        (self.project / "main.gd").write_text(
            'extends Node\nfunc _ready():\n    print("PROBE_READY")\n    get_tree().quit()\n')
        (self.project / "export_presets.cfg").write_text(
            '[preset.0]\nname="Linux"\nplatform="Linux"\nrunnable=true\nexport_filter="all_resources"\n'
            'include_filter=""\nexclude_filter=""\nexport_path="build.pck"\n[preset.0.options]\n'
            'binary_format/architecture="x86_64"\n')
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")

    def git(self, *args):
        return subprocess.check_output(["git", "-c", "user.name=fixture", "-c",
                                        "user.email=fixture@example.invalid", *args], cwd=self.project)

    def test_tracked_only(self):
        (self.project / "main.gd").write_text("dirty")
        (self.project / "local").touch()
        snapshot(self.project, self.out)
        self.assertIn("PROBE_READY", (self.out / "main.gd").read_text())
        self.assertFalse((self.out / "local").exists())
        self.assertEqual((self.project / "main.gd").read_text(), "dirty")

    def test_cached_files_blocked(self):
        (self.project / ".godot").mkdir()
        (self.project / ".godot/cache").touch()
        self.git("add", "-f", ".godot")
        self.git("commit", "-qm", "cache")
        with self.assertRaises(ValueError):
            snapshot(self.project, self.out)

    def test_version_mismatch(self):
        with patch("scripts.godot_pack_check.shutil.which", return_value=__file__), \
             patch("scripts.godot_pack_check.subprocess.run") as run:
            run.return_value.returncode = 0
            with self.assertRaisesRegex(ValueError, "version mismatch"):
                check(self.project, self.out, "godot", "other", "Linux", "READY")
            self.assertEqual(run.call_count, 1)

    def test_editor_reports_error_with_zero_exit(self):
        def emit(*args, **kwargs):
            kwargs["stdout"].write(b"SCRIPT ERROR: broken\n")
            return subprocess.CompletedProcess(args, 0)
        with patch("scripts.godot_pack_check.shutil.which", return_value=__file__), \
             patch("scripts.godot_pack_check.subprocess.run", side_effect=emit):
            with self.assertRaisesRegex(ValueError, "version failed"):
                check(self.project, self.out, "godot", "a", "Linux", "READY")

    @unittest.skipUnless(os.getenv("FORGE_GODOT_VERSION"), "opt-in installed Godot editor")
    def test_installed_engine(self):
        report = check(self.project, self.out, os.getenv("FORGE_GODOT", "godot"),
                       os.environ["FORGE_GODOT_VERSION"], "Linux", "PROBE_READY")
        self.assertEqual(report["pack_sha256"], sha(self.out / "game.pck"))
        self.assertEqual(report["result"], "PASS")
        self.assertFalse((self.project / ".godot").exists())
