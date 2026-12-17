"""Synthetic PNG containers for contract tests, never art or gameplay evidence."""
import hashlib
import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

from scripts.visual_targets import audit, describe


def png(colour):
    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data)))
    return (b"\x89PNG\r\n\x1a\n" +
            chunk(b"IHDR", struct.pack(">IIBBBBB", 16, 9, 8, 2, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress((b"\0"+bytes(colour)*16)*9)) +
            chunk(b"IEND", b""))


class VisualTargets(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.path = self.root / "targets.json"
        self.after = self.root / "review.json"
        for n, col in [("ref", [1, 2, 3]), ("run", [2, 3, 4])]:
            (self.root / (n+".png")).write_bytes(png(col))
        self.state = dict(id="shelf", png="ref.png", canvas=[1600, 900],
                          sha256=describe(self.root/"ref.png")["sha256"],
                          intent="Read the catalogue", action="Pick the first book",
                          source="original", type="serif 24", icons="ink, 48 square",
                          interface="paper", review="line length checked",
                          metrics=dict(icon_width=[48, 3], title_height=[36, 2]))
        self.target = dict(format="visual-targets/1", revision="design 3", scope="shelf only",
                           direction="ink on paper", required=["shelf"], screens=[self.state])
        self.save()
        self.shot = dict(id="shelf", png="run.png",
                         sha256=describe(self.root/"run.png")["sha256"],
                         measured=dict(icon_width=51, title_height=36),
                         route="Open shelf", input="mouse",
                         observation="long title stays visible", verdict="reviewed")
        self.report = dict(format="visual-review/1", build="fixture", screens=[self.shot],
                           targets_sha256=hashlib.sha256(self.path.read_bytes()).hexdigest())

    def save(self):
        self.path.write_text(json.dumps(self.target), encoding="utf-8")

    def check(self):
        self.after.write_text(json.dumps(self.report), encoding="utf-8")
        return audit(self.path, self.after)

    def test_distinct_stages(self):
        self.assertEqual(audit(self.path)["stage"], "targets only")
        self.assertEqual(self.check()["stage"], "reported geometry")

    def test_incomplete_flow(self):
        self.target["required"].append("resolution")
        self.save()
        with self.assertRaisesRegex(ValueError, "states"):
            audit(self.path)

    def test_no_text_substitute(self):
        (self.root/"ref.png").write_text("art description")
        with self.assertRaisesRegex(ValueError, "PNG"):
            audit(self.path)

    def test_outside_image(self):
        self.state["png"] = "../ref.png"
        self.save()
        with self.assertRaisesRegex(ValueError, "unsafe"):
            audit(self.path)

    def test_missing_style(self):
        for key in ("icons", "type", "interface", "review", "metrics", "action"):
            tmp = self.state.pop(key)
            self.save()
            with self.assertRaises(ValueError):
                audit(self.path)
            self.state[key] = tmp

    def test_incorrect_or_invalid_crop(self):
        for crop in ([0, 0, 40, 10], [0, 0, 5, 8], [0, 0, 0, 0]):
            self.state["crop"] = crop
            self.save()
            with self.assertRaises(ValueError):
                audit(self.path)

    def test_reused_mockup(self):
        (self.root/"run.png").write_bytes((self.root/"ref.png").read_bytes())
        self.shot["sha256"] = self.state["sha256"]
        with self.assertRaisesRegex(ValueError, "reused"):
            self.check()

    def test_stale_report_and_changed_bytes(self):
        self.target["revision"] = "changed"
        self.save()
        with self.assertRaisesRegex(ValueError, "stale"):
            self.check()
        (self.root/"ref.png").write_bytes(png([10, 10, 10]))
        with self.assertRaisesRegex(ValueError, "changed"):
            audit(self.path)

    def test_unmeasured_and_drift(self):
        for value in (52, True, -1, None, float("nan"), float("inf")):
            self.shot["measured"]["icon_width"] = value
            with self.assertRaisesRegex(ValueError, "icon_width"):
                self.check()
        del self.shot["measured"]["icon_width"]
        with self.assertRaisesRegex(ValueError, "incomplete"):
            self.check()

    def test_declared_failure_is_not_pass(self):
        self.shot["verdict"] = "fix"
        with self.assertRaisesRegex(ValueError, "outstanding"):
            self.check()

    def test_corrupt_png(self):
        image = self.root/"ref.png"
        data = image.read_bytes()
        for bad in (data[:-1], data[:26]+b"x"+data[27:]):
            image.write_bytes(bad)
            with self.assertRaisesRegex(ValueError, "PNG"):
                audit(self.path)

    def test_first_page_cannot_define_capacity(self):
        self.state["collection"] = dict(basis="inventory rule", initial=40, maximum=80,
                                        visible=20, overflow="fixed", control="next")
        self.save()
        with self.assertRaisesRegex(ValueError, "only fits"):
            audit(self.path)
        self.state["collection"]["overflow"] = "pages"
        self.save()
        self.report["targets_sha256"] = hashlib.sha256(self.path.read_bytes()).hexdigest()
        self.shot["counts"] = [0, 1, 19, 20, 40, 80]
        with self.assertRaisesRegex(ValueError, "occupancies"):
            self.check()
        self.shot["counts"].append(21)
        self.shot["boundary_evidence"] = "fixture report; no actual game tested"
        self.assertEqual(self.check()["stage"], "reported geometry")

    def test_invalid_capacity(self):
        self.state["collection"] = dict(basis="design", initial=8, maximum=5,
                                        visible=5, overflow="pages", control="wheel")
        self.save()
        with self.assertRaisesRegex(ValueError, "limits"):
            audit(self.path)

    def lock(self):
        for name, colour in (("cast", [5, 6, 7]), ("old", [8, 9, 10])):
            (self.root / (name + ".png")).write_bytes(png(colour))
        self.refs = [
            dict(id=k, status=status, origin="synthetic", rights="test only", png=k + ".png",
                 sha256=describe(self.root / (k + ".png"))["sha256"])
            for k, status in (("cast", "active"), ("old", "reserve"))]
        self.rule = dict(id="lead", subject="keeper", role="identity", reference="cast",
                         keep="amber scarf", exclude="portrait scale", states=["shelf"])
        self.target["continuity"] = dict(basis="revision 3", references=self.refs,
                                         rules=[self.rule])
        self.shot["checks"] = [dict(id="lead", result="matched", finding="scarf visible")]
        self.artifact = self.root / "fixture.bin"
        self.artifact.write_bytes(b"test build")
        self.report["build_sha256"] = hashlib.sha256(self.artifact.read_bytes()).hexdigest()
        self.bind()

    def bind(self):
        self.save()
        self.report["targets_sha256"] = hashlib.sha256(self.path.read_bytes()).hexdigest()

    def test_one_model_multiple_states_and_roles(self):
        self.lock()
        self.target["screens"].append(dict(self.state, id="counter"))
        self.target["required"].append("counter")
        self.rule["states"].append("counter")
        self.target["continuity"]["rules"].append(
            dict(self.rule, id="hand", role="pose", states=["counter"], keep="open palm"))
        (self.root / "counter.png").write_bytes(png([21, 22, 23]))
        shot = dict(self.shot, id="counter", png="counter.png",
                    sha256=describe(self.root / "counter.png")["sha256"])
        self.report["screens"].append(shot)
        self.bind()
        with self.assertRaisesRegex(ValueError, "continuity observations"):
            self.check()
        shot["checks"] = shot["checks"] + [
            dict(id="hand", result="matched", finding="open palm visible")]
        self.assertEqual(self.check()["screens"], 2)
        self.assertEqual(audit(self.path, self.after, self.artifact)["build"], "fixture")

    def test_reserve_or_retired_cannot_define_identity(self):
        self.lock()
        for status in ("reserve", "retired"):
            self.refs[0]["status"] = status
            self.save()
            with self.assertRaisesRegex(ValueError, "inactive reference"):
                audit(self.path)

    def test_unselected_image_not_runtime_evidence(self):
        self.lock()
        self.shot.update(png="old.png", sha256=self.refs[1]["sha256"])
        with self.assertRaisesRegex(ValueError, "reused image"):
            self.check()

    def test_cannot_reactivate_reserve_as_target(self):
        self.lock()
        self.state.update(png="old.png", sha256=self.refs[1]["sha256"])
        self.save()
        with self.assertRaisesRegex(ValueError, "inactive target"):
            audit(self.path)

    def test_duplicate_reference_cannot_change_status(self):
        self.lock()
        self.refs.append(dict(self.refs[0], id="copy", status="retired"))
        self.save()
        with self.assertRaisesRegex(ValueError, "registered twice"):
            audit(self.path)

    def test_one_authority_per_role(self):
        self.lock()
        self.target["continuity"]["rules"].append(dict(self.rule, id="alternate"))
        self.save()
        with self.assertRaisesRegex(ValueError, "conflicting direction"):
            audit(self.path)

    def test_declared_source_changed(self):
        self.lock()
        (self.root / "cast.png").write_bytes(png([2, 2, 2]))
        with self.assertRaisesRegex(ValueError, "image changed"):
            self.check()

    def test_all_states_must_be_in_rules(self):
        self.lock()
        self.target["screens"].append(dict(self.state, id="return"))
        self.target["required"].append("return")
        self.save()
        with self.assertRaisesRegex(ValueError, "without continuity"):
            audit(self.path)
        self.rule["states"] = ["shelf", "missing"]
        self.save()
        with self.assertRaisesRegex(ValueError, "unknown state"):
            audit(self.path)

    def test_measurements_do_not_clear_visible_drift(self):
        self.lock()
        check = self.shot["checks"][0]
        check["result"] = "drift"
        with self.assertRaisesRegex(ValueError, "unresolved lead"):
            self.check()
        check.update(result="matched", finding=" ")
        with self.assertRaisesRegex(ValueError, "finding"):
            self.check()

    def test_omit_reference_limits(self):
        self.lock()
        self.rule["exclude"] = ""
        self.save()
        with self.assertRaisesRegex(ValueError, "exclude"):
            audit(self.path)

    def test_build_changed(self):
        self.lock()
        self.check()
        self.artifact.write_bytes(b"different build")
        with self.assertRaisesRegex(ValueError, "different build bytes"):
            audit(self.path, self.after, self.artifact)
        with self.assertRaisesRegex(ValueError, "requires --review"):
            audit(self.path, artifact=self.artifact)

    def test_unknown_build(self):
        self.lock()
        self.report["build_sha256"] = "z" * 64
        with self.assertRaisesRegex(ValueError, "lowercase build"):
            self.check()
