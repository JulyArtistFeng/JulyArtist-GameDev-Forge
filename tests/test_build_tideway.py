import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from scripts.build_tideway import build, generate, neighbors, solve

SAMPLE = Path(__file__).resolve().parents[1] / "examples/tideway.json"


class TidewayTests(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(SAMPLE.read_bytes())

    def test_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            a = build(SAMPLE, Path(temp)/"a")
            b = build(SAMPLE, Path(temp)/"b")
            self.assertEqual(a, b)
            data = (Path(temp)/"a/index.html").read_bytes()
            self.assertEqual(a["html_sha256"], hashlib.sha256(data).hexdigest())
            self.assertNotIn(b"@@GAME@@", data)
            self.assertLess(len(data), 32000)
            with self.assertRaises(FileExistsError):
                build(SAMPLE, Path(temp)/"a")

    def test_distinct_playable_briefs(self):
        results = set()
        for seed in (1, 17, 72026, 2026):
            self.doc["seed"] = seed
            stages = generate(self.doc)["stages"]
            results.add(str(stages))
            for spec, level in zip(self.doc["stages"], stages, strict=True):
                cells, n = level["path"], spec["size"]
                self.assertEqual(len(set(cells)), spec["lights"])
                self.assertTrue(all(0 <= v < n*n for v in cells))
                self.assertTrue(all(b in neighbors(a,n) for a,b in zip(cells,cells[1:])))
                self.assertEqual(solve(sorted(cells), n, cells[0], cells[-1]), [cells])
        self.assertEqual(len(results), 4)

    def test_no_wrapping(self):
        self.assertNotIn(4, neighbors(3,4))
        self.assertEqual(solve([0,1,3], 4, 0,3), [])

    def test_reject_ambiguous(self):
        self.assertEqual(len(solve(list(range(9)),3,0,8)), 2)

    def test_invalid_specs(self):
        for key, value in (("size", True), ("lights", 100), ("size", 9), ("rule", "custom")):
            data = json.loads(SAMPLE.read_bytes())
            data["stages"][0][key] = value
            with self.assertRaises(ValueError):
                generate(data)

    def test_title_is_inert(self):
        with tempfile.TemporaryDirectory() as temp:
            sample = Path(temp)/"brief.json"
            self.doc["title"] = "</script>"
            sample.write_text(json.dumps(self.doc))
            build(sample, Path(temp)/"game")
            self.assertIn(b"\\u003c/script>", (Path(temp)/"game/index.html").read_bytes())
