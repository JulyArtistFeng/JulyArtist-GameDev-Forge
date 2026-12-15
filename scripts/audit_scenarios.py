"""Check positive/negative routing coverage for every child Skill."""
import argparse
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.audit_skills import audit


def audit_cases(data, root=ROOT):
    skill_names=set(audit(root)["names"])-{"gamedev-forge"}
    if type(data) is not dict or set(data)!={"format","cases"} or data.get("format")!="gamedev-forge-routing-cases/1":
        raise ValueError("expected gamedev-forge-routing-cases/1")
    cases=data["cases"]
    if type(cases) is not list or not cases:
        raise ValueError("routing cases must be a non-empty list")
    ids=[]
    coverage={name:{"positive":0,"negative":0} for name in skill_names}
    for case in cases:
        if type(case) is not dict or set(case)!={"id","skill","polarity","prompt","rationale"}:
            raise ValueError("invalid routing case fields")
        if type(case["id"]) is not str or not case["id"].replace("-", "").isalnum() or case["id"] != case["id"].lower():
            raise ValueError("invalid routing case id")
        if case["skill"] not in skill_names:
            raise ValueError(f"unknown routed Skill: {case['skill']}")
        if case["polarity"] not in {"positive","negative"}:
            raise ValueError("polarity must be positive or negative")
        if not all(type(case[k]) is str and case[k].strip() for k in ("prompt","rationale")):
            raise ValueError("routing prompt and rationale are required")
        ids.append(case["id"])
        coverage[case["skill"]][case["polarity"]]+=1
    if len(ids)!=len(set(ids)):
        raise ValueError("duplicate routing case ID")
    missing=[name for name,counts in coverage.items() if not counts["positive"] or not counts["negative"]]
    if missing:
        raise ValueError(f"missing positive or negative routing coverage: {sorted(missing)}")
    return {"result":"PASS","cases":len(cases),"skills_covered":len(coverage),"coverage":coverage,"scope":"coverage lint only; does not execute an AI model to judge routing"}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases",type=Path,default=ROOT/"evals/routing-cases.json")
    args=parser.parse_args()
    try:
        print(json.dumps(audit_cases(json.loads(args.cases.read_text(encoding="utf-8"))),ensure_ascii=False))
        return 0
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print(json.dumps({"result":"INVALID","reason":str(exc)},ensure_ascii=False))
        return 2

if __name__=="__main__":
    raise SystemExit(main())
