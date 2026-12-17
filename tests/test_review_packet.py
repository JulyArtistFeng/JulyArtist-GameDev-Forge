from pathlib import Path
import struct
import tempfile
import unittest
import wave
import zlib

from scripts.lumenfall_evidence import ASSETS, ROUTES, bundle, save
from scripts.review_packet import PROFILES, STATES, assess, digest, inspect, page


def sample(number):
    def chunk(kind, buf):
        return struct.pack(">I", len(buf)) + kind + buf + struct.pack(">I", zlib.crc32(kind+buf))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes([0, number, 0, 0]))) + chunk(b"IEND", b""))


class ReviewPacket(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = self.root = Path(temp.name)
        specs = [dict(title=title, tests=[dict(projectName=project, status="expected",
                 expectedStatus="passed", results=[dict(status="passed")])]) for project, title in ROUTES.values()]
        save(root / "playwright.json", dict(errors=[], stats=dict(unexpected=0, flaky=0,
             startTime="2026-01-01T00:00:00Z"), suites=[dict(file="lumenfall.spec.js", specs=specs)]))
        for name in ASSETS:
            (root / name).write_bytes(name.encode())
        ledger = bundle(root, root, "a"*40)
        data = self.data = dict(commit=ledger["commit"], build_sha256=ledger["build_sha256"],
                                assets={name: digest(root / name) for name in ASSETS})
        n = 0
        for profile in PROFILES:
            audio = root / (profile + ".wav")
            with wave.open(str(audio), "wb") as stream:
                stream.setparams((1, 2, 44100, 0, "NONE", "NONE"))
                stream.writeframes(b"\x01\x00"*32768)
            states = {}
            for key in STATES:
                n += 1
                image = root / f"{profile}-{key}.png"
                image.write_bytes(sample(n))
                states[key] = dict(file=image.name, sha256=digest(image),
                                   state=dict(mode="playing" if key == "restart" else key,
                                              beaconActive=key == "won", shardsCollected=3 if key == "won" else 0))
            data[profile] = dict(states=states, viewport=dict(width=1, height=1), wav=digest(audio), rate=44100)
        save(root / "capture.json", data)
        self.binding, self.items = inspect(root)
        self.report = dict(format="lumenfall-review/1", reviewer="test fixture", binding=dict(self.binding),
                           items={k: dict(result="accept", note="synthetic case") for k in self.items})

    def test_complete(self):
        html = page(self.binding, self.items)
        self.assertEqual(html.count("<article "), 12)
        self.assertEqual(assess(self.binding, self.items, self.report)["result"], "REPORTED_ACCEPTANCE")

    def test_unresolved(self):
        self.report["items"]["mobile.wav"]["result"] = "unassessed"
        self.assertEqual(assess(self.binding, self.items, self.report)["unresolved"], ["mobile.wav"])

    def test_other_run(self):
        self.report["binding"]["capture_sha256"] = "0"*64
        with self.assertRaises(ValueError):
            assess(self.binding, self.items, self.report)

    def test_incomplete(self):
        del self.report["items"]["mobile-won.png"]
        with self.assertRaises(ValueError):
            assess(self.binding, self.items, self.report)

    def test_changed_assets(self):
        self.data["assets"]["game.js"] = "b"*64
        save(self.root / "capture.json", self.data)
        with self.assertRaises(ValueError):
            inspect(self.root)

    def test_replaced_audio(self):
        (self.root / "desktop.wav").write_bytes(b"replaced")
        with self.assertRaises(ValueError):
            inspect(self.root)

    def test_missing_frame(self):
        (self.root / "mobile-won.png").unlink()
        with self.assertRaises(OSError):
            inspect(self.root)

    def test_bad_restart(self):
        self.data["desktop"]["states"]["restart"]["state"]["shardsCollected"] = 3
        save(self.root / "capture.json", self.data)
        with self.assertRaises(ValueError):
            inspect(self.root)
