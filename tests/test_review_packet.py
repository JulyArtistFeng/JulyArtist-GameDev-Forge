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

    def review_round(self, verdict):
        from scripts.review_followup import collect
        self.report["items"]["mobile.wav"]["result"] = verdict
        save(self.root / "one.json", self.report)
        return collect(self.root, [self.root / "one.json"])

    def test_conflict_generates_blocked_task(self):
        from scripts.review_followup import generate, read_json
        self.review_round("accept")
        self.report["reviewer"] = "separate reviewer"
        self.report["items"]["mobile.wav"].update(result="revise", note="Review the sound level")
        save(self.root / "two.json", self.report)
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "tasks"
            args = (self.root, [self.root / "two.json", self.root / "one.json"], out)
            report = generate(*args)
            self.assertEqual(report["result"], "BLOCKED")
            self.assertEqual(report["tasks"], {"mobile.wav": "reconcile-mobile-wav.json"})
            task = read_json((out / "reconcile-mobile-wav.json").read_bytes())
            self.assertEqual(task["status"], "blocked")
            with self.assertRaises(FileExistsError):
                generate(*args)

    def test_duplicate_reviewer(self):
        from scripts.review_followup import collect
        self.review_round("revise")
        self.report["reviewer"] = " TEST   Fixture "
        save(self.root / "two.json", self.report)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            collect(self.root, [self.root / "one.json", self.root / "two.json"])

    def test_unassessed_does_not_create_repair(self):
        from scripts.review_followup import compare
        report, tasks = compare(self.review_round("unassessed"))
        self.assertEqual(report["result"], "BLOCKED")
        self.assertEqual(tasks["mobile.wav"]["task"]["id"], "inspect-mobile-wav")

    def test_repair_is_planned(self):
        from scripts.review_followup import compare
        _, tasks = compare(self.review_round("revise"))
        self.assertEqual(tasks["mobile.wav"]["status"], "planned")
        self.assertEqual(tasks["mobile.wav"]["evidence"], [])

    def test_refuses_stale_or_changed_roster(self):
        from scripts.review_followup import compare
        old = self.review_round("revise")
        new = self.review_round("accept")
        with self.assertRaisesRegex(ValueError, "later"):
            compare(new, old)
        new["responses"] = {}
        with self.assertRaisesRegex(ValueError, "roster"):
            compare(new, old)

    def test_resolution_requires_new_bytes(self):
        from scripts.review_followup import compare
        old = self.review_round("revise")
        new = self.review_round("accept")
        new["started"] = "2026-01-02T00:00:00+00:00"
        for field in ("capture_sha256", "commit", "build_sha256"):
            with self.assertRaises(ValueError):
                compare(new, old)
            new["binding"][field] = "b" * len(old["binding"][field])
        with self.assertRaisesRegex(ValueError, "unchanged"):
            compare(new, old)
        new["rows"]["mobile.wav"]["media_sha256"] = "c"*64
        report, tasks = compare(new, old)
        self.assertEqual(report["changes"]["mobile.wav"], "reported_resolved")
        self.assertEqual(tasks, {})

    def test_new_issue_survives_recheck(self):
        from scripts.review_followup import compare
        old = self.review_round("accept")
        new = self.review_round("revise")
        new["started"] = "2026-01-02T00:00:00+00:00"
        new["binding"]["capture_sha256"] = "c"*64
        report, tasks = compare(new, old)
        self.assertEqual(report["changes"]["mobile.wav"], "new_issue")
        self.assertIn("mobile.wav", tasks)
