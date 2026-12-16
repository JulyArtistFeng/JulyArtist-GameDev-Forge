import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProductionBenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "evals/production-benchmark-cases.json").read_text(encoding="utf-8"))

    def test_benchmark_case_contract(self):
        self.assertEqual(self.data["format"], "gamedev-forge-production-benchmarks/1")
        self.assertEqual(len(self.data["cases"]), 4)
        self.assertEqual(len(self.data["dimensions"]), 12)
        ids = [case["id"] for case in self.data["cases"]]
        self.assertEqual(len(ids), len(set(ids)))
        for case in self.data["cases"]:
            for field in ("id", "category", "request", "required_inputs", "required_capabilities",
                          "acceptance", "hard_failures", "expected_evidence"):
                self.assertIn(field, case)
                self.assertTrue(case[field])
            self.assertGreaterEqual(len(case["acceptance"]), 3)

    def test_benchmark_protocol_controls_comparison(self):
        text = (ROOT / "docs/PRODUCTION_BENCHMARK_PROTOCOL.md").read_text(encoding="utf-8").lower()
        for phrase in ("direct single agent", "production orchestrator", "same host/model",
                       "fresh conversation/session", "human playtest", "hard failures",
                       "elapsed minutes", "target device"):
            self.assertIn(phrase, text)

    def test_results_template_has_required_columns(self):
        with (ROOT / "evals/production-results-template.csv").open(encoding="utf-8", newline="") as handle:
            columns = next(csv.reader(handle))
        for field in ("evaluation_id", "mode", "host", "model", "skill_pack_commit",
                      "case_id", "attempt", "build_pass", "design_fidelity", "visual_quality",
                      "audio_quality", "signature_experience", "human_playtest", "creative_quality", "scope_discipline", "elapsed_minutes",
                      "regressions", "scope_violations", "false_claims", "evidence_ref"):
            self.assertIn(field, columns)
        self.assertEqual(len(columns), len(set(columns)))


if __name__ == "__main__":
    unittest.main()
