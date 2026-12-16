import copy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.validate_playtest_session import validate


ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "examples/playtest-session.json").read_text(encoding="utf-8"))


class PlaytestSessionTests(unittest.TestCase):
    def test_example_is_valid_and_labeled_as_agent_exploration(self):
        result = validate(copy.deepcopy(BASE))
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(result["session_type"], "agent_exploration")
        self.assertEqual(result["findings"], 1)

    def test_agent_exploration_cannot_claim_human_participant(self):
        data = copy.deepcopy(BASE)
        data["participant"] = {"pseudonym": "P-01"}
        with self.assertRaisesRegex(ValueError, "must not masquerade"):
            validate(data)

    def test_external_human_requires_consent_and_pseudonym(self):
        data = copy.deepcopy(BASE)
        data["session_type"] = "external_human"
        data["operator"]["kind"] = "team_member"
        data["participant"] = {"pseudonym": "P-01"}
        data["consent"] = {"participation": True, "recording": False,
                           "notice_version": "notice-1", "recording_refs": []}
        self.assertEqual(validate(data)["session_type"], "external_human")
        data["consent"]["participation"] = False
        with self.assertRaisesRegex(ValueError, "consent is required"):
            validate(data)

    def test_recording_requires_explicit_permission(self):
        data = copy.deepcopy(BASE)
        data["session_type"] = "external_human"
        data["operator"]["kind"] = "team_member"
        data["participant"] = {"pseudonym": "P-01"}
        data["consent"] = {"participation": True, "recording": False,
                           "notice_version": "notice-1", "recording_refs": ["clip.mp4"]}
        with self.assertRaisesRegex(ValueError, "recording consent"):
            validate(data)

    def test_finding_must_reference_observed_step_and_evidence(self):
        data = copy.deepcopy(BASE)
        data["findings"][0]["step_id"] = "missing"
        with self.assertRaisesRegex(ValueError, "observed route step"):
            validate(data)
        data = copy.deepcopy(BASE)
        data["findings"][0]["evidence_refs"] = []
        with self.assertRaisesRegex(ValueError, "evidence_refs"):
            validate(data)

    def test_complete_requires_all_routes_complete(self):
        data = copy.deepcopy(BASE)
        data["outcome"] = "complete"
        data["routes"][1]["status"] = "partial"
        with self.assertRaisesRegex(ValueError, "every planned route"):
            validate(data)

    def test_timestamp_requires_timezone_and_order(self):
        data = copy.deepcopy(BASE)
        data["started_at"] = "2026-12-16T10:00:00"
        with self.assertRaisesRegex(ValueError, "timezone"):
            validate(data)
        data = copy.deepcopy(BASE)
        data["ended_at"] = "2026-12-16T09:00:00Z"
        with self.assertRaisesRegex(ValueError, "precedes"):
            validate(data)

    def test_full_commit_sha_required(self):
        data = copy.deepcopy(BASE)
        data["project"]["commit"] = "abc123"
        with self.assertRaisesRegex(ValueError, "40-character"):
            validate(data)


if __name__ == "__main__":
    unittest.main()
