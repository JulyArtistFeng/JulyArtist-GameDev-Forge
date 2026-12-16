import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ProductionSkillContracts(unittest.TestCase):
    def text(self,name): return (ROOT/"skills"/name/"SKILL.md").read_text(encoding="utf-8").lower()
    def test_game_loop_enforces_demo_quality(self):
        t=self.text("game-loop")
        for x in ("player-ready","production-intent art and audio","ordinary controls","iteration log"): self.assertIn(x,t)
    def test_asset_pipeline_tracks_rights(self):
        t=self.text("asset-production")
        for x in ("game-art-manifest/1","provenance","placeholder","actual game"): self.assertIn(x,t)
    def test_audio_requires_listening(self):
        t=self.text("audio-design")
        for x in ("game-audio-manifest/1","listen to the actual mix","placeholder music","not assessed"): self.assertIn(x,t)
    def test_independent_review_does_not_fake_blindness(self):
        t=self.text("independent-review")
        for x in ("fresh isolated context","do not claim independent","read-only"): self.assertIn(x,t)
    def test_test_engineering_includes_runner_validation(self):
        t=self.text("test-engineering")
        for x in ("failing test first","runner itself","semantic mutation","prefer no test over a brittle"): self.assertIn(x,t)
if __name__=="__main__": unittest.main()
