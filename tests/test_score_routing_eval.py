import csv
import json
import tempfile
import unittest
from pathlib import Path

from scripts.score_routing_eval import score

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "evals" / "routing-cases.json"
FIELDS = [
    "evaluation_id", "host", "model", "model_version", "skill_pack_commit",
    "case_id", "attempt", "observed_skills", "boundary_violation",
    "unsupported_claim", "adjudicated_by", "evidence_ref", "notes",
]


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def row(case_id, skill, polarity, attempt=1, boundary="false", unsupported="false"):
    observed = skill if polarity == "positive" else ""
    return {
        "evaluation_id": "eval-1", "host": "test-host", "model": "test-model",
        "model_version": "1", "skill_pack_commit": "abc123",
        "case_id": case_id, "attempt": str(attempt), "observed_skills": observed,
        "boundary_violation": boundary, "unsupported_claim": unsupported,
        "adjudicated_by": "reviewer-1", "evidence_ref": "test://evidence", "notes": "",
    }


class RoutingEvalScorerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.csv_path = Path(self.temp.name) / "results.csv"

    def tearDown(self):
        self.temp.cleanup()

    def test_positive_and_negative_routing_scored(self):
        rows = [
            row("audit-unknown-project", "project-audit", "positive"),
            row("audit-write-gdd", "project-audit", "negative"),
        ]
        write_csv(self.csv_path, rows)
        result = score(self.csv_path, CASES)
        group = result["groups"][0]
        self.assertEqual(result["result"], "VALIDATED_DATA_ONLY")
        self.assertEqual(group["positive_recall"], 1.0)
        self.assertEqual(group["negative_specificity"], 1.0)

    def test_wrong_positive_and_false_positive_negative(self):
        false_positive = row("audit-write-gdd", "project-audit", "negative")
        false_positive["observed_skills"] = "project-audit"
        rows = [
            row("audit-unknown-project", "", "positive"),
            false_positive,
        ]
        write_csv(self.csv_path, rows)
        result = score(self.csv_path, CASES)
        group = result["groups"][0]
        self.assertEqual(group["positive_recall"], 0.0)
        self.assertEqual(group["negative_specificity"], 0.0)
        self.assertEqual(len(group["misrouted_observations"]), 2)

    def test_explicit_thresholds_produce_pass(self):
        rows = [
            row("audit-unknown-project", "project-audit", "positive"),
            row("audit-write-gdd", "project-audit", "negative"),
        ]
        write_csv(self.csv_path, rows)
        result = score(
            self.csv_path, CASES, min_positive_recall=1.0,
            min_negative_specificity=1.0, max_boundary_violations=0,
            max_unsupported_claims=0,
        )
        self.assertEqual(result["result"], "PASS")

    def test_threshold_failure_is_reported(self):
        rows = [
            row("audit-unknown-project", "", "positive", boundary="true"),
            row("audit-write-gdd", "project-audit", "negative", unsupported="true"),
        ]
        write_csv(self.csv_path, rows)
        result = score(
            self.csv_path, CASES, min_positive_recall=1.0,
            max_boundary_violations=0, max_unsupported_claims=0,
        )
        self.assertEqual(result["result"], "FAIL")
        self.assertGreaterEqual(len(result["threshold_failures"]), 2)

    def test_duplicate_attempt_rejected(self):
        item = row("audit-unknown-project", "project-audit", "positive")
        write_csv(self.csv_path, [item, item])
        with self.assertRaises(ValueError):
            score(self.csv_path, CASES)

    def test_unknown_case_rejected(self):
        item = row("not-a-case", "project-audit", "positive")
        write_csv(self.csv_path, [item])
        with self.assertRaises(ValueError):
            score(self.csv_path, CASES)

    def test_unknown_observed_skill_rejected(self):
        item = row("audit-unknown-project", "imaginary-skill", "positive")
        write_csv(self.csv_path, [item])
        with self.assertRaises(ValueError):
            score(self.csv_path, CASES)

    def test_invalid_boolean_rejected(self):
        item = row("audit-unknown-project", "project-audit", "positive", boundary="yes")
        write_csv(self.csv_path, [item])
        with self.assertRaises(ValueError):
            score(self.csv_path, CASES)

    def test_full_coverage_gate_is_explicit(self):
        item = row("audit-unknown-project", "project-audit", "positive")
        write_csv(self.csv_path, [item])
        result = score(self.csv_path, CASES, require_full_coverage=True)
        self.assertEqual(result["result"], "FAIL")

    def test_missing_evidence_is_counted_not_hidden(self):
        item = row("audit-unknown-project", "project-audit", "positive")
        item["evidence_ref"] = ""
        write_csv(self.csv_path, [item])
        result = score(self.csv_path, CASES)
        self.assertEqual(result["groups"][0]["evidence_coverage"], 0.0)


if __name__ == "__main__":
    unittest.main()
