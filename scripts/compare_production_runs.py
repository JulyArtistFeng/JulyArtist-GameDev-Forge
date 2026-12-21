"""Compare matched production attempts without inferring a product ranking."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import statistics

CASES = json.loads((Path(__file__).resolve().parents[1] / "evals/production-benchmark-cases.json").read_bytes())
DIMENSIONS = CASES["dimensions"]
CONTROLS = ("case", "brief_sha256", "baseline", "host", "model", "tools", "device",
            "engine", "budget_minutes", "budget_usd")
METRICS = ("minutes_to_build", "minutes_to_approval", "cost_usd", "interventions", "regressions")


COORDINATION = ("rework_minutes", "integration_conflicts", "retries", "journey_passed", "evidence_coverage")


def coordination(row):
    details = row.get("coordination")
    if details is None:
        return dict.fromkeys(COORDINATION)
    expected = {"rework_minutes", "integration_conflicts", "retries", "journey", "criteria"}
    require(type(details) is dict and set(details) == expected, "invalid coordination record")
    for field in ("integration_conflicts", "retries", "rework_minutes"):
        v = details[field]
        require(v is None or (known(v) and (field == "rework_minutes" or type(v) is int)), "invalid "+field)
    outcome = details["journey"]
    require(outcome in (None, "pass", "fail"), "invalid journey result")
    criteria = details["criteria"]
    require(type(criteria) is dict and criteria and all(nonempty(k) and k.strip() == k for k in criteria)
            and all(v in ("verified", "missing", "rejected", None) for v in criteria.values()),
            "invalid acceptance criteria")
    coverage = None if None in criteria.values() else sum(v == "verified" for v in criteria.values())/len(criteria)
    return dict(rework_minutes=details["rework_minutes"], integration_conflicts=details["integration_conflicts"],
                retries=details["retries"], journey_passed=None if outcome is None else int(outcome == "pass"),
                evidence_coverage=coverage)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def known(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def nonempty(s):
    return isinstance(s, str) and s.strip()


def template():
    row = dict.fromkeys(CONTROLS + METRICS)
    row["coordination"] = dict(rework_minutes=None, integration_conflicts=None, retries=None,
                               journey=None, criteria={"replace-with-criterion-id": None})
    row.update(case=CASES["cases"][0]["id"], outcome=None, hard_failures=[], evidence=None,
               human_review=False, scores=dict.fromkeys(DIMENSIONS))
    return {"format": "production-pairs/1", "arms": ["direct", "forge"],
            "pairs": [{"id": "pilot-1", "direct": row, "forge": json.loads(json.dumps(row))}]}


def check(row):
    require(row["case"] in {c["id"] for c in CASES["cases"]}, "unknown benchmark case")
    require(all(nonempty(row[k]) for k in CONTROLS[:-2]), "missing comparison conditions")
    digest = row["brief_sha256"]
    require(len(digest) == 64 and all(c in "0123456789abcdef" for c in digest), "invalid brief digest")
    require(known(row["budget_minutes"]) and row["budget_minutes"] > 0 and known(row["budget_usd"]),
            "invalid time or cost budget")
    require(row["outcome"] in ("complete", "failed", "blocked"), "invalid outcome")
    require(nonempty(row["evidence"]), "missing run evidence reference")
    require(isinstance(row["hard_failures"], list) and all(nonempty(x) for x in row["hard_failures"]),
            "invalid failure list")
    require(type(row["human_review"]) is bool, "invalid review flag")
    for key in METRICS:
        value = row[key]
        require(value is None or known(value), "invalid " + key)
        if value is not None and key in ("interventions", "regressions"):
            require(type(value) is int, "expected count for " + key)
    if row["minutes_to_approval"] is not None:
        require(row["minutes_to_build"] is not None and
                row["minutes_to_approval"] >= row["minutes_to_build"], "approval precedes build")
    require(isinstance(row["scores"], dict) and set(row["scores"]) == set(DIMENSIONS), "invalid score dimensions")
    for key, value in row["scores"].items():
        require(value is None or (type(value) is int and 1 <= value <= 5), "invalid score " + key)


def compare(doc):
    require(doc["format"] == "production-pairs/1", "unknown format")
    arms = doc["arms"]
    require(type(arms) is list and len(arms) == 2 and all(nonempty(x) and x != "id" for x in arms)
            and len(set(arms)) == 2, "expected two distinct arms")
    pairs = doc["pairs"]
    require(type(pairs) is list and pairs, "no trials")
    evidence, ids, conditions = set(), set(), None
    criterion_ids = None
    observed = {}
    for pair in pairs:
        require(set(pair) == {"id", *arms} and nonempty(pair["id"]) and pair["id"] not in ids,
                "unpaired or repeated attempt")
        ids.add(pair["id"])
        for arm in arms:
            row = pair[arm]
            check(row)
            observed[pair["id"], arm] = coordination(row)
            if row.get("coordination") is not None:
                ids_now = set(row["coordination"]["criteria"])
                if criterion_ids is None:
                    criterion_ids = ids_now
                require(ids_now == criterion_ids, "different acceptance criteria")
            current = {k: row[k] for k in CONTROLS}
            if conditions is None:
                conditions = current
            require(current == conditions, "conditions differ across runs")
            require(row["evidence"].strip() not in evidence, "reused run reference")
            evidence.add(row["evidence"].strip())

    def complete(row):
        return (row["outcome"] == "complete" and not row["hard_failures"]
                and coordination(row)["journey_passed"] != 0)

    results = {}
    for arm in arms:
        rows = [p[arm] for p in pairs]
        results[arm] = dict(attempts=len(rows), completed=sum(map(complete, rows)),
                            outcomes=dict(Counter(r["outcome"] for r in rows)),
                            human_reviews=sum(r["human_review"] for r in rows),
                            hard_failures={p["id"]: p[arm]["hard_failures"] for p in pairs if p[arm]["hard_failures"]},
                            missing={k: sum(r[k] is None for r in rows) for k in METRICS})
        results[arm]["journeys"] = dict(Counter(
            {0: "fail", 1: "pass", None: "not_assessed"}[observed[p["id"], arm]["journey_passed"]]
            for p in pairs))
    differences = {}
    for key in (*METRICS, *DIMENSIONS, *COORDINATION):
        values = []
        for p in pairs:
            left, right = [p[a] for a in arms]
            if key in COORDINATION:
                left, right = [observed[p["id"], a] for a in arms]
            elif key in DIMENSIONS:
                if not all(r["human_review"] and complete(r) for r in (left, right)):
                    continue
                left, right = left["scores"], right["scores"]
            elif key.startswith("minutes_") and not all(map(complete, (left, right))):
                continue
            if left[key] is not None and right[key] is not None:
                values.append(right[key] - left[key])
        differences[key] = dict(pairs=len(values), omitted=len(pairs)-len(values),
                                median_delta=statistics.median(values) if values else None)
    return dict(conditions=conditions, arms=results, pilot=len(pairs) < 3,
                coordination_criteria=sorted(criterion_ids or []),
                direction=f"{arms[1]} minus {arms[0]}", paired=differences,
                scope="Self-reported inputs. Verify evidence and review independence separately.")


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate JSON key")
    return dict(pairs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.add_mutually_exclusive_group(required=True)
    args.add_argument("--template", action="store_true")
    args.add_argument("--input", type=Path)
    options = parser.parse_args()
    try:
        result = template() if options.template else compare(json.loads(
            options.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique))
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError, TypeError, KeyError, OverflowError) as error:
        parser.exit(2, str(error)+"\n")
