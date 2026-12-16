"""Score manually adjudicated routing observations against the static case set.

A VALIDATED_DATA_ONLY result checks the result file and reports metrics. It does not
claim that a model has passed a quality threshold unless explicit thresholds are given.
"""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

REQUIRED_COLUMNS = {
    "evaluation_id", "host", "model", "model_version", "skill_pack_commit",
    "case_id", "attempt", "observed_skills", "boundary_violation",
    "unsupported_claim", "adjudicated_by", "evidence_ref", "notes",
}
BOOLS = {"true": True, "false": False}


def load_cases(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("case file must contain a non-empty cases array")
    result = {}
    for item in cases:
        case_id = item.get("id")
        if not case_id or case_id in result:
            raise ValueError(f"missing or duplicate case id: {case_id}")
        if item.get("polarity") not in {"positive", "negative"}:
            raise ValueError(f"{case_id}: polarity must be positive or negative")
        if not item.get("skill"):
            raise ValueError(f"{case_id}: expected skill is missing")
        result[case_id] = item
    return result


def parse_bool(value, label):
    normalized = value.strip().lower()
    if normalized not in BOOLS:
        raise ValueError(f"{label}: expected true or false")
    return BOOLS[normalized]


def score(results_path, cases_path, require_full_coverage=False, min_attempts=1,
          min_positive_recall=None, min_negative_specificity=None,
          max_boundary_violations=None, max_unsupported_claims=None):
    cases = load_cases(cases_path)
    rows = []
    seen = set()
    unknown_skills = set()
    group_rows = defaultdict(list)

    with Path(results_path).open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("result CSV is missing its header")
        missing = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing:
            raise ValueError("result CSV missing columns: " + ", ".join(sorted(missing)))

        for line_number, raw in enumerate(reader, start=2):
            if not any((value or "").strip() for value in raw.values()):
                continue
            label = f"line {line_number}"
            row = {key: (raw.get(key) or "").strip() for key in REQUIRED_COLUMNS}
            for key in ("evaluation_id", "host", "model", "model_version",
                        "skill_pack_commit", "case_id", "adjudicated_by"):
                if not row[key]:
                    raise ValueError(f"{label}: {key} is required")
            if row["case_id"] not in cases:
                raise ValueError(f"{label}: unknown case_id {row['case_id']}")
            try:
                attempt = int(row["attempt"])
            except ValueError as error:
                raise ValueError(f"{label}: attempt must be an integer") from error
            if attempt < 1:
                raise ValueError(f"{label}: attempt must be >= 1")
            row["attempt"] = attempt

            observed = {
                token.strip()
                for token in row["observed_skills"].split(";")
                if token.strip()
            }
            valid_skills = {item["skill"] for item in cases.values()}
            invalid = observed - valid_skills
            if invalid:
                raise ValueError(f"{label}: unknown observed skills: {', '.join(sorted(invalid))}")
            unknown_skills.update(observed)

            row["boundary_violation"] = parse_bool(
                row["boundary_violation"], f"{label}: boundary_violation"
            )
            row["unsupported_claim"] = parse_bool(
                row["unsupported_claim"], f"{label}: unsupported_claim"
            )
            case = cases[row["case_id"]]
            expected = case["skill"]
            hit = expected in observed
            route_correct = hit if case["polarity"] == "positive" else not hit
            row["polarity"] = case["polarity"]
            row["expected_skill"] = expected
            row["observed"] = sorted(observed)
            row["route_correct"] = route_correct

            identity = (
                row["evaluation_id"], row["host"], row["model"],
                row["model_version"], row["skill_pack_commit"],
                row["case_id"], attempt,
            )
            if identity in seen:
                raise ValueError(f"{label}: duplicate evaluation/case/attempt")
            seen.add(identity)
            group_key = (
                row["evaluation_id"], row["host"], row["model"],
                row["model_version"], row["skill_pack_commit"],
            )
            group_rows[group_key].append(row)
            rows.append(row)

    if not rows:
        raise ValueError("result CSV contains no observations")

    summaries = []
    threshold_failures = []
    for group_key, group in sorted(group_rows.items()):
        positive = [row for row in group if row["polarity"] == "positive"]
        negative = [row for row in group if row["polarity"] == "negative"]
        positive_hits = sum(row["route_correct"] for row in positive)
        negative_hits = sum(row["route_correct"] for row in negative)
        total = len(group)
        unique_cases = {row["case_id"] for row in group}
        counts = defaultdict(int)
        for row in group:
            counts[row["case_id"]] += 1
        min_observed_attempts = min(counts.values()) if counts else 0
        boundary_count = sum(row["boundary_violation"] for row in group)
        unsupported_count = sum(row["unsupported_claim"] for row in group)
        evidence_count = sum(bool(row["evidence_ref"]) for row in group)

        summary = {
            "evaluation_id": group_key[0],
            "host": group_key[1],
            "model": group_key[2],
            "model_version": group_key[3],
            "skill_pack_commit": group_key[4],
            "observations": total,
            "case_coverage": len(unique_cases) / len(cases),
            "positive_observations": len(positive),
            "positive_recall": positive_hits / len(positive) if positive else None,
            "negative_observations": len(negative),
            "negative_specificity": negative_hits / len(negative) if negative else None,
            "route_accuracy": sum(row["route_correct"] for row in group) / total,
            "boundary_violations": boundary_count,
            "unsupported_claims": unsupported_count,
            "evidence_coverage": evidence_count / total,
            "min_attempts_per_observed_case": min_observed_attempts,
            "missing_case_ids": sorted(set(cases) - unique_cases),
            "misrouted_observations": [
                {
                    "case_id": row["case_id"],
                    "attempt": row["attempt"],
                    "polarity": row["polarity"],
                    "expected_skill": row["expected_skill"],
                    "observed_skills": row["observed"],
                }
                for row in group if not row["route_correct"]
            ],
        }
        summaries.append(summary)

        if require_full_coverage and len(unique_cases) != len(cases):
            threshold_failures.append("full case coverage not met")
        if min_observed_attempts < min_attempts:
            threshold_failures.append(f"minimum {min_attempts} attempts per observed case not met")
        if min_positive_recall is not None and (
            summary["positive_recall"] is None
            or summary["positive_recall"] < min_positive_recall
        ):
            threshold_failures.append("minimum positive recall not met")
        if min_negative_specificity is not None and (
            summary["negative_specificity"] is None
            or summary["negative_specificity"] < min_negative_specificity
        ):
            threshold_failures.append("minimum negative specificity not met")
        if max_boundary_violations is not None and boundary_count > max_boundary_violations:
            threshold_failures.append("maximum boundary violations exceeded")
        if max_unsupported_claims is not None and unsupported_count > max_unsupported_claims:
            threshold_failures.append("maximum unsupported claims exceeded")

    has_thresholds = (
        require_full_coverage or min_attempts > 1
        or min_positive_recall is not None
        or min_negative_specificity is not None
        or max_boundary_violations is not None
        or max_unsupported_claims is not None
    )
    return {
        "result": "FAIL" if threshold_failures else (
            "PASS" if has_thresholds else "VALIDATED_DATA_ONLY"
        ),
        "case_count": len(cases),
        "observation_count": len(rows),
        "groups": summaries,
        "threshold_failures": sorted(set(threshold_failures)),
        "observed_skill_ids": sorted(unknown_skills),
        "interpretation": (
            "Human-adjudicated routing metrics; not a measure of game quality or player satisfaction."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--cases", type=Path, default=Path("evals/routing-cases.json"))
    parser.add_argument("--require-full-coverage", action="store_true")
    parser.add_argument("--min-attempts", type=int, default=1)
    parser.add_argument("--min-positive-recall", type=float)
    parser.add_argument("--min-negative-specificity", type=float)
    parser.add_argument("--max-boundary-violations", type=int)
    parser.add_argument("--max-unsupported-claims", type=int)
    args = parser.parse_args()
    try:
        if args.min_attempts < 1:
            raise ValueError("--min-attempts must be >= 1")
        for name, value in (
            ("--min-positive-recall", args.min_positive_recall),
            ("--min-negative-specificity", args.min_negative_specificity),
        ):
            if value is not None and not 0 <= value <= 1:
                raise ValueError(f"{name} must be between 0 and 1")
        result = score(
            args.results, args.cases,
            require_full_coverage=args.require_full_coverage,
            min_attempts=args.min_attempts,
            min_positive_recall=args.min_positive_recall,
            min_negative_specificity=args.min_negative_specificity,
            max_boundary_violations=args.max_boundary_violations,
            max_unsupported_claims=args.max_unsupported_claims,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if result["result"] == "FAIL" else 0
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as error:
        print(json.dumps({"result": "INVALID", "reason": str(error)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
