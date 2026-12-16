import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

class ProductionSkillContracts(unittest.TestCase):
    def text(self,name): return (ROOT/"skills"/name/"SKILL.md").read_text(encoding="utf-8").lower()
    def doc(self,name): return (ROOT/"docs"/name).read_text(encoding="utf-8").lower()

    def test_game_loop_enforces_demo_quality(self):
        t=self.text("game-loop")
        for x in ("player-ready","production-intent art and audio","ordinary controls","iteration log"): self.assertIn(x,t)

    def test_asset_pipeline_tracks_rights_and_golden_samples(self):
        t=self.text("asset-production")
        for x in ("game-art-manifest/1","provenance","placeholder","actual game","golden samples","visual production bible","no large asset batch"): self.assertIn(x,t)

    def test_audio_requires_listening_and_musical_identity(self):
        t=self.text("audio-design")
        for x in ("game-audio-manifest/1","listen to the actual game mix","placeholder music","not assessed","signature motif","mono compatibility","loop seams"): self.assertIn(x,t)

    def test_game_loop_blocks_content_scale_until_art_audio_gate(self):
        t=self.text("game-loop")
        for x in ("art_audio_first_production.md","content expansion","gates 0–4","golden samples","do not begin broad"): self.assertIn(x,t)

    def test_art_audio_pipeline_orders_bibles_samples_slice_and_scale(self):
        t=self.doc("ART_AUDIO_FIRST_PRODUCTION.md")
        for x in ("gate 0","gate 1","gate 2","gate 3","gate 4","gate 5","visual production bible","audio production bible","golden samples","content expansion","human reviewer"): self.assertIn(x,t)
        self.assertLess(t.index("gate 2"),t.index("gate 5"))
        self.assertLess(t.index("gate 4"),t.index("gate 5"))

    def test_production_bible_templates_cover_visual_and_audio_identity(self):
        visual=(ROOT/"examples"/"VISUAL_PRODUCTION_BIBLE_TEMPLATE.md").read_text(encoding="utf-8").lower()
        audio=(ROOT/"examples"/"AUDIO_PRODUCTION_BIBLE_TEMPLATE.md").read_text(encoding="utf-8").lower()
        for x in ("camera","silhouette","palette","animation","ui visual language","performance budget"): self.assertIn(x,visual)
        for x in ("sonic identity","signature motif","cue/state map","adaptive transitions","bus hierarchy","target playback"): self.assertIn(x,audio)

    def test_gate_review_template_requires_build_evidence_and_human_signoff(self):
        t=self.doc("ART_AUDIO_GATE_REVIEW_TEMPLATE.md")
        for x in ("source commit","build id","target hardware","visual scorecard","audio scorecard","human reviewer","content scale allowed","not assessed"): self.assertIn(x,t)

    def test_player_gate_distinguishes_internal_greybox_from_content_scale(self):
        t=self.doc("PLAYER_READY_DEMO_GATE.md")
        for x in ("content-scale gate","internal greybox","human reviewer","not assessed"): self.assertIn(x,t)

    def test_independent_review_does_not_fake_blindness(self):
        t=self.text("independent-review")
        for x in ("fresh isolated context","do not claim independent","read-only"): self.assertIn(x,t)

    def test_test_engineering_includes_runner_validation(self):
        t=self.text("test-engineering")
        for x in ("failing test first","runner itself","semantic mutation","prefer no test over a brittle"): self.assertIn(x,t)

if __name__=="__main__": unittest.main()
