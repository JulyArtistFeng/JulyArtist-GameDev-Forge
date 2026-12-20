import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.build_studio import ROOT, render
from scripts.build_tideway import solve


class StudioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = render().decode()
        cls.payload = cls.page.split('id="assets">', 1)[1].split('</script>', 1)[0]
        cls.bundle = json.loads(cls.payload)

    def test_reproducible(self):
        self.assertEqual(render(), self.page.encode())
        self.assertLess(len(render()), 150000)

    def test_sandbox_and_embedding(self):
        self.assertNotIn("<", self.payload)
        self.assertIn('sandbox="allow-scripts"', self.page)
        self.assertNotIn('src="game.js"', self.bundle["game"])
        self.assertNotIn('href="styles.css"', self.bundle["game"])
        self.assertIn("window.__LUMENFALL__", self.bundle["game"])

    def test_playable_variants(self):
        self.assertEqual(len(self.bundle["variants"]), 6)
        for variant in self.bundle["variants"]:
            self.assertEqual(len(variant), 8)
            for stage in variant:
                path = stage["path"]
                self.assertEqual(solve(sorted(path), stage["size"], path[0], path[-1]), [path])

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "studio.html"
            output.write_bytes(b"existing")
            r = subprocess.run([sys.executable, str(ROOT / "scripts/build_studio.py"), str(output)],
                               capture_output=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertEqual(output.read_bytes(), b"existing")
