"""Validate a creative-quality-review/1 record without inferring quality from its score alone."""
import argparse
import json
import re
from pathlib import Path

DIMENSIONS={"identity","originality","coherence","emotional_impact","player_agency","memorability","restraint"}
MODES={"concept_review","slice_review","postmortem_review"}
VERDICTS={"ready_for_next_gate","revise","blocked"}

def insist(condition,message):
    if not condition: raise ValueError(message)

def obj(value,required,label):
    insist(type(value) is dict,label+" must be an object")
    missing=set(required)-set(value)
    extra=set(value)-set(required)
    insist(not missing and not extra,label+" fields missing="+str(sorted(missing))+" extra="+str(sorted(extra)))

def nonempty(value,label):
    insist(type(value) is str and value.strip(),label+" must be non-empty text")

def validate(data):
    required=("format","review_id","mode","design_revision","target_player","constraints","build","reviewer","dimensions","strength_to_preserve","weakness","proposals","verdict","limitations")
    obj(data,required,"review")
    insist(data["format"]=="creative-quality-review/1","unknown creative review format")
    insist(type(data["review_id"]) is str and re.fullmatch(r"[a-z0-9][a-z0-9-]{2,63}",data["review_id"]),"invalid review_id")
    insist(data["mode"] in MODES,"unknown review mode")
    for key in ("design_revision","target_player","strength_to_preserve","weakness"): nonempty(data[key],key)
    insist(type(data["constraints"]) is list and all(type(x) is str and x.strip() for x in data["constraints"]),"constraints must be a text list")
    build=data["build"]
    if data["mode"]=="concept_review":
        insist(build is None,"concept_review must not claim a runtime build")
    elif build is not None:
        obj(build,("commit","build_id","route"),"build")
        insist(type(build["commit"]) is str and re.fullmatch(r"[0-9a-fA-F]{40}",build["commit"]),"build.commit must be a full SHA")
        for key in ("build_id","route"): nonempty(build[key],"build."+key)
    else:
        raise ValueError("slice_review and postmortem_review require exact build identity")
    reviewer=data["reviewer"]
    obj(reviewer,("kind","id"),"reviewer")
    insist(reviewer["kind"] in ("agent","team_member","external_reviewer"),"unknown reviewer.kind")
    nonempty(reviewer["id"],"reviewer.id")
    dimensions=data["dimensions"]
    insist(type(dimensions) is list and dimensions,"at least one dimension is required")
    seen=set()
    for item in dimensions:
        obj(item,("id","score","rationale","evidence_refs","confidence"),"dimension")
        insist(item["id"] in DIMENSIONS and item["id"] not in seen,"unknown or duplicate dimension")
        seen.add(item["id"])
        insist(type(item["score"]) is int and 1<=item["score"]<=5,"dimension score must be integer 1..5")
        nonempty(item["rationale"],"dimension.rationale")
        insist(type(item["evidence_refs"]) is list and all(type(x) is str and x.strip() for x in item["evidence_refs"]),"evidence_refs must be a text list")
        insist(item["confidence"] in ("low","medium","high"),"unknown confidence")
        if data["mode"]!="concept_review":
            insist(item["evidence_refs"],"build review dimensions require evidence references")
    proposals=data["proposals"]
    insist(type(proposals) is list and len(proposals)<=3,"at most three proposals are allowed")
    proposal_ids=set()
    for item in proposals:
        fields=("id","problem","proposal","player_benefit","identity_fit","effort","risk","simplifies_or_replaces","validation","requires_design_approval")
        obj(item,fields,"proposal")
        nonempty(item["id"],"proposal.id")
        insist(item["id"] not in proposal_ids,"duplicate proposal id")
        proposal_ids.add(item["id"])
        for key in ("problem","proposal","simplifies_or_replaces","validation"): nonempty(item[key],"proposal."+key)
        insist(item["player_benefit"] in ("low","medium","high"),"unknown player_benefit")
        insist(item["identity_fit"] in ("weak","moderate","strong"),"unknown identity_fit")
        insist(item["effort"] in ("XS","S","M","L","XL"),"unknown effort")
        insist(item["risk"] in ("low","medium","high"),"unknown risk")
        insist(type(item["requires_design_approval"]) is bool,"requires_design_approval must be boolean")
    verdict=data["verdict"]
    insist(verdict in VERDICTS,"unknown verdict")
    if verdict=="ready_for_next_gate":
        insist(seen==DIMENSIONS,"ready verdict requires all seven creative dimensions")
        insist(not data["proposals"] and not any(d["score"]<=2 for d in dimensions),"ready verdict conflicts with unresolved proposals or severe dimension scores")
    insist(type(data["limitations"]) is list and all(type(x) is str and x.strip() for x in data["limitations"]),"limitations must be a text list")
    if verdict=="blocked": insist(data["limitations"],"blocked verdict must state missing evidence or blockers")
    return {"result":"PASS","format":data["format"],"mode":data["mode"],"dimensions":len(dimensions),"proposals":len(proposals),"verdict":verdict,"scope":"record consistency only; does not authenticate evidence or certify creative quality"}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=Path)
    args=parser.parse_args()
    try:
        print(json.dumps(validate(json.loads(args.file.read_text(encoding="utf-8-sig"))),ensure_ascii=False))
        return 0
    except (OSError,ValueError,TypeError,KeyError) as error:
        parser.exit(2,"CHECK: "+str(error)+"\n")

if __name__=="__main__":
    raise SystemExit(main())
