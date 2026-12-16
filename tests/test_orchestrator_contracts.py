import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class OrchestratorContracts(unittest.TestCase):
    def test_orchestrator_preserves_design_authority_and_single_agent_default(self):
        text = (ROOT / "skills/production-orchestrator/SKILL.md").read_text(encoding="utf-8").lower()
        for phrase in ("julyartist-gdd-forge", "single accountable producer", "mode a",
                       "mode b", "never silently change approved design", "do not claim a capability"):
            self.assertIn(phrase, text)

    def test_orchestrator_enforces_art_audio_first_and_signature_experience(self):
        text = (ROOT / "skills/production-orchestrator/SKILL.md").read_text(encoding="utf-8").lower()
        for phrase in ("art_audio_first_production.md", "signature_experience_standard.md",
                       "golden samples", "presentation-first playable slice", "human sign-off"):
            self.assertIn(phrase, text)

    def test_agent_operating_model_requires_real_isolation_for_parallelism(self):
        text = (ROOT / "docs/AGENT_OPERATING_MODEL.md").read_text(encoding="utf-8").lower()
        for phrase in ("separate context", "separate worktrees", "one writer per file",
                       "single orchestrator", "proposal-only", "do not simulate parallelism"):
            self.assertIn(phrase, text)

    def test_signature_experience_has_timed_journey_and_human_gate(self):
        text = (ROOT / "docs/SIGNATURE_EXPERIENCE_STANDARD.md").read_text(encoding="utf-8").lower()
        for phrase in ("first 10 seconds", "first 60 seconds", "first 3–5 minutes",
                       "signature moment", "human playtest", "not human player feedback"):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
