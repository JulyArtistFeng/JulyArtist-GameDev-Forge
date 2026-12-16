#!/usr/bin/env python3
"""Validate a persistent gamedev-project-state/1 file and its gate dependencies."""
import argparse
import json
import re
from pathlib import Path, PurePosixPath

ID = re.compile(r"^[a-z][a-z0-9-]{0,63}$")
HASH = re.compile(r"^[a-f0-9]{64}$")
GATES = ("intake", "project-audit", "architecture", "visual-audio-bible",
         "golden-samples", "playable-slice", "pipeline-lock", "content-scale", "release")
STAGES = {"intake", "audit", "architecture", "visual_audio", "golden_samples",
          "playable_slice", "pipeline_lock", "content_scale", "alpha", "beta", "release"}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def safe_path(value, label):
    need(type(value) is str and value and value == value.strip()
         and "\\" not in value and ":" not in value, f"invalid {label}")
    path = PurePosixPath(value)
    need(not path.is_absolute() and ".." not in path.parts
         and path.as_posix() == value, f"unsafe {label}")


def fields(obj, required, label):
    need(type(obj) is dict, f"{label} must be an object")
    need(set(obj) == set(required),
         f"{label} fields mismatch: missing={sorted(set(required)-set(obj))}, unexpected={sorted(set(obj)-set(required))}")


def validate(doc):
    top = {"format","project","design","engine","platforms","current_stage","gates",
           "production","work","references","learning","created_at","updated_at"}
    fields(doc, top, "project state")
    need(doc["format"] == "gamedev-project-state/1", "unsupported project state format")

    project = doc["project"]
    fields(project, {"id","name","repository","baseline_commit"}, "project")
    need(type(project["id"]) is str and ID.fullmatch(project["id"]), "invalid project id")
    need(type(project["name"]) is str and project["name"].strip(), "invalid project name")
    need(project["repository"] is None or (type(project["repository"]) is str and project["repository"].strip()), "invalid repository")
    need(project["baseline_commit"] is None or (type(project["baseline_commit"]) is str and project["baseline_commit"].strip()), "invalid baseline commit")

    design = doc["design"]
    fields(design, {"authority","format","revision","manifest_path","manifest_sha256","unit_ids"}, "design")
    need(design["format"] in {"gdd-handoff/1","user-spec/1","none"}, "invalid design format")
    need(design["authority"] in {"GDD-Forge","user-approved-spec","none"}, "invalid design authority")
    need(design["revision"] is None or (type(design["revision"]) is str and design["revision"].strip()), "invalid design revision")
    if design["manifest_path"] is not None:
        safe_path(design["manifest_path"], "design manifest path")
    digest = design["manifest_sha256"]
    need(digest is None or (type(digest) is str and HASH.fullmatch(digest)), "invalid design manifest hash")
    need((design["manifest_path"] is None) == (digest is None), "design manifest path and hash must be supplied together")
    units = design["unit_ids"]
    need(type(units) is list and all(type(x) is str and ID.fullmatch(x) for x in units), "invalid design unit IDs")
    need(len(units) == len(set(units)), "duplicate design unit IDs")
    if design["format"] == "gdd-handoff/1":
        need(design["authority"] == "GDD-Forge" and design["revision"] and design["manifest_path"] and digest and units,
             "GDD-Forge handoff requires authority, revision, manifest path/hash and unit IDs")
    elif design["format"] == "user-spec/1":
        need(design["authority"] == "user-approved-spec" and design["revision"], "user-spec requires approved authority and revision")
    else:
        need(design["authority"] == "none" and design["revision"] is None and not units,
             "no design handoff must not imply approved design")

    engine = doc["engine"]
    fields(engine, {"status","name","version"}, "engine")
    need(engine["status"] in {"undecided","proposed","approved"}, "invalid engine status")
    for key in ("name","version"):
        need(engine[key] is None or (type(engine[key]) is str and engine[key].strip()), f"invalid engine {key}")
    if engine["status"] == "undecided":
        need(engine["name"] is None and engine["version"] is None, "undecided engine must not imply a selection")
    if engine["status"] == "approved":
        need(engine["name"] and engine["version"], "approved engine requires exact name and version")

    platforms = doc["platforms"]
    need(type(platforms) is list and all(type(x) is str and x.strip() for x in platforms), "invalid platforms")
    need(len(platforms) == len(set(platforms)), "duplicate platforms")
    need(doc["current_stage"] in STAGES, "invalid current stage")

    gates = doc["gates"]
    need(type(gates) is list, "gates must be an array")
    by_id = {}
    for gate in gates:
        fields(gate, {"id","status","evidence_refs","blockers","decision_by","reason"}, "gate")
        need(gate["id"] in GATES and gate["id"] not in by_id, "unknown or duplicate gate id")
        need(gate["status"] in {"pending","pass","fail","blocked","not_assessed","not_applicable"}, "invalid gate status")
        need(type(gate["evidence_refs"]) is list and all(type(x) is str and x.strip() for x in gate["evidence_refs"]), "invalid gate evidence refs")
        need(len(gate["evidence_refs"]) == len(set(gate["evidence_refs"])), "duplicate gate evidence refs")
        for ref in gate["evidence_refs"]:
            safe_path(ref, "gate evidence reference")
        need(type(gate["blockers"]) is list and all(type(x) is str and x.strip() for x in gate["blockers"]), "invalid gate blockers")
        need(gate["decision_by"] is None or (type(gate["decision_by"]) is str and gate["decision_by"].strip()), "invalid gate decision owner")
        need(gate["reason"] is None or type(gate["reason"]) is str, "invalid gate reason")
        if gate["status"] == "pass":
            need(gate["evidence_refs"] and gate["decision_by"], f"{gate['id']}: PASS requires evidence and reviewer/approver")
        if gate["status"] == "not_applicable":
            need(gate["reason"] and gate["decision_by"], f"{gate['id']}: NOT_APPLICABLE requires reason and approver")
        by_id[gate["id"]] = gate
    need(set(by_id) == set(GATES), "all nine production gates must be represented")

    if by_id["content-scale"]["status"] == "pass":
        prerequisites = ("visual-audio-bible","golden-samples","playable-slice","pipeline-lock")
        need(all(by_id[x]["status"] in {"pass","not_applicable"} for x in prerequisites),
             "content-scale PASS requires visual/audio bible, golden samples, playable slice and pipeline lock")
    if by_id["release"]["status"] == "pass":
        need(all(by_id[x]["status"] in {"pass","not_applicable"} for x in GATES[:-1]),
             "release PASS requires every preceding gate to pass or be approved not_applicable")

    production = doc["production"]
    fields(production, {"visual_bible_path","audio_bible_path","style_contract_path","art_manifest_path","audio_manifest_path"}, "production")
    for key, value in production.items():
        if value is not None:
            safe_path(value, key)

    work = doc["work"]
    fields(work, {"active_task_ids","blocked_task_ids","completed_task_ids"}, "work")
    all_task_ids = []
    for key, values in work.items():
        need(type(values) is list and all(type(x) is str and ID.fullmatch(x) for x in values), f"invalid {key}")
        need(len(values) == len(set(values)), f"duplicate IDs in {key}")
        all_task_ids.extend(values)
    need(len(all_task_ids) == len(set(all_task_ids)), "a task cannot be active, blocked and completed at the same time")

    refs = doc["references"]
    fields(refs, {"decisions_path","evidence_root","project_lessons_path"}, "references")
    for key, value in refs.items():
        safe_path(value, key)

    learning = doc["learning"]
    fields(learning, {"scope","shared_write_policy"}, "learning")
    need(learning["scope"] in {"project_only","shared_verified"}, "invalid learning scope")
    need(learning["shared_write_policy"] == "proposal_only", "shared learning must remain proposal-only")

    for key in ("created_at","updated_at"):
        need(type(doc[key]) is str and doc[key].strip(), f"missing {key}")
    return {"result":"PASS","project_id":project["id"],"stage":doc["current_stage"],
            "gate_count":len(gates),"passed_gates":sum(x["status"]=="pass" for x in gates),
            "task_count":len(all_task_ids),"scope":"project-state structure and gate dependencies only; no game/runtime behavior executed"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state", type=Path)
    args = parser.parse_args()
    try:
        doc = json.loads(args.state.read_text(encoding="utf-8-sig"))
        print(json.dumps(validate(doc), ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"result":"INVALID","reason":str(error)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
