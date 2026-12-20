import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts.build_tideway import ROOT, build as web
from scripts.build_tideway_godot import build
from scripts.godot_pack_check import check

BRIEF = ROOT / "examples/tideway.json"


class GodotJourney(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.work = Path(folder.name)
        self.project = self.work / "play"

    def test_same_levels(self):
        report = build(BRIEF, self.project)
        web(BRIEF, self.work / "browser")
        game = (self.work / "browser/index.html").read_bytes()
        payload = re.search(rb'<script id="brief" type="application/json">(.*?)</script>', game)[1]
        script = (self.project / "main.gd").read_bytes()
        self.assertEqual(base64.b64decode(re.search(rb'const PAYLOAD := "([^"]+)"', script)[1]), payload)
        self.assertEqual(report["game_sha256"], hashlib.sha256(payload).hexdigest())
        self.assertEqual(report["stages"], 8)

    def test_labels_are_data(self):
        spec = json.loads(BRIEF.read_bytes())
        spec["title"] = '"$variable"'
        path = self.work/"custom.json"
        path.write_text(json.dumps(spec))
        build(path, self.project)
        self.assertNotIn("$variable", (self.project/"main.gd").read_text(encoding="utf-8"))

    def test_no_overwrite(self):
        self.project.mkdir()
        with self.assertRaises(FileExistsError):
            build(BRIEF, self.project)
        self.assertFalse(list(self.project.iterdir()))

    @unittest.skipUnless(os.getenv("FORGE_GODOT_VERSION"), "needs installed Godot editor")
    def test_source_and_pack(self):
        report = build(BRIEF, self.project)
        for args in (["init", "-q"], ["add", "."], ["commit", "-qm", "Tideway"]):
            subprocess.run(["git", "-c", "user.name=build", "-c", "user.email=test@example.invalid",
                            *args], cwd=self.project, check=True)
        marker = f'TIDEWAY_OK {report["stages"]} {report["game_sha256"]}'
        out = self.work/"evidence"
        with patch.dict(os.environ, FORGE_TIDEWAY_TEST="1"):
            check(self.project, out, os.getenv("FORGE_GODOT", "godot"),
                  os.environ["FORGE_GODOT_VERSION"], "Linux", marker)
        stages = json.loads(BRIEF.read_bytes())["stages"]
        for step in ("startup", "replay"):
            text = (out/(step+".log")).read_text(encoding="utf-8")
            self.assertNotIn("leaked at exit", text)
            self.assertEqual([line for line in text.splitlines() if line.startswith("STAGE_OK")],
                             [f'STAGE_OK {i} {s["lights"]}' for i, s in enumerate(stages, 1)])
