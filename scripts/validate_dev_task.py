#!/usr/bin/env python3
"""Validate the structure and safe path references of a gamedev-dev-task/1 record."""
import argparse
import json
import re
from pathlib import Path, PurePosixPath

ID = re.compile(r"[a-z][a-z0-9-]{0,63}\Z")
HASH = re.compile(r"[a-f0-9]{64}\Z")
TOP = {"format", "project", "source_design", "task", "execution", "acceptance", "recovery", "status", "evidence", "deviations"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def is_id(value):
    return type(value) is str and ID.fullmatch(value) is not None


def is_hash(value):
    return type(value) is str and HASH.fullmatch(value) is not None


def fields(obj, required, optional=(), label="object"):
    require(type(obj) is dict, f"{label} must be an object")
    required, optional = set(required), set(optional)
    require(required <= set(obj), f"{label} missing fields: {sorted(required - set(obj))}")
    require(set(obj) <= required | optional, f"{label} has unexpected fields: {sorted(set(obj) - required - optional)}")


def unique(items, label):
    require(len(items) == len(set(items)), f"duplicate {label}")


def safe_relative(value, label):
    require(type(value) is str and value and "\\" not in value and ":" not in value, f"invalid {label}")
    path = PurePosixPath(value)
    require(not path.is_absolute() and ".." not in path.parts and path.as_posix() == value, f"unsafe {label}")


def validate_engine(engine, label):
    fields(engine, {"status", "name", "version"}, label=label)
    require(engine["status"] in {"undecided", "proposed", "approved"}, f"invalid {label} status")
    require(engine["name"] is None or (type(engine["name"]) is str and engine["name"].strip()), f"invalid {label} name")
    require(engine["version"] is None or (type(engine["version"]) is str and engine["version"].strip()), f"invalid {label} version")
    if engine["status"] == "approved":
        require(engine["name"] and engine["version"], f"approved {label} requires name and version")
    if engine["status"] == "undecided":
        require(engine["name"] is None and engine["version"] is None, f"undecided {label} must not imply a selected engine")


def validate(doc):
    fields(doc, TOP, label="task record")
    require(doc["format"] == "gamedev-dev-task/1", "expected gamedev-dev-task/1")
    project, source, task, execution, recovery = (doc[k] for k in ("project", "source_design", "task", "execution", "recovery"))

    fields(project, {"id", "name", "baseline_commit"}, {"engine", "platforms"}, "project")
    require(is_id(project["id"]) and type(project["name"]) is str and project["name"].strip(), "invalid project identity")
    require(project["baseline_commit"] is None or type(project["baseline_commit"]) is str, "invalid baseline_commit")
    if "engine" in project:
        validate_engine(project["engine"], "project engine")
    if "platforms" in project:
        require(type(project["platforms"]) is list and all(type(x) is str and x.strip() for x in project["platforms"]), "invalid project platforms")

    fields(source, {"authority", "format", "revision"}, {"manifest_path", "manifest_sha256", "unit_ids"}, "source_design")
    require(source["authority"] in {"GDD-Forge", "user-approved-spec"}, "invalid design authority")
    require(source["format"] in {"gdd-handoff/1", "user-spec/1", "none"}, "unsupported source design format")
    require(source["revision"] is None or type(source["revision"]) is str, "invalid source revision")
    if "manifest_path" in source and source["manifest_path"] is not None:
        safe_relative(source["manifest_path"], "manifest_path")
    manifest_hash = source.get("manifest_sha256")
    require(manifest_hash is None or is_hash(manifest_hash), "invalid manifest hash")
    require((source.get("manifest_path") is None) == (manifest_hash is None), "manifest path and hash must be supplied together")
    unit_ids = source.get("unit_ids", [])
    require(type(unit_ids) is list and all(is_id(x) for x in unit_ids), "invalid source unit IDs")
    unique(unit_ids, "source unit IDs")
    if source["format"] == "gdd-handoff/1":
        require(source["authority"] == "GDD-Forge" and source.get("manifest_path") and manifest_hash and unit_ids, "GDD-Forge handoff requires manifest path, hash and unit IDs")
    if source["format"] == "user-spec/1":
        require(source["authority"] == "user-approved-spec", "user-spec/1 must have user-approved-spec authority")

    fields(task, {"id", "title", "objective", "priority", "risk", "scope_in", "scope_out", "requirement_ids"}, label="task")
    require(is_id(task["id"]) and type(task["title"]) is str and task["title"].strip(), "invalid task identity")
    require(type(task["objective"]) is str and task["objective"].strip(), "missing task objective")
    require(task["priority"] in {"P0", "P1", "P2", "P3"}, "invalid priority")
    require(task["risk"] in {"low", "medium", "high", "critical"}, "invalid risk")
    for key in ("scope_in", "scope_out"):
        require(type(task[key]) is list and all(type(x) is str and x.strip() for x in task[key]), f"invalid {key}")
    requirement_ids = task["requirement_ids"]
    require(type(requirement_ids) is list and all(is_id(x) for x in requirement_ids), "invalid requirement IDs")
    unique(requirement_ids, "requirement IDs")
    if unit_ids:
        require(set(requirement_ids) <= set(unit_ids), "task references a unit outside the supplied design handoff")

    fields(execution, {"engine", "dependencies", "steps", "files_in_scope"}, label="execution")
    validate_engine(execution["engine"], "execution engine")
    require(type(execution["dependencies"]) is list and all(is_id(x) for x in execution["dependencies"]), "invalid dependencies")
    unique(execution["dependencies"], "dependencies")
    steps = execution["steps"]
    require(type(steps) is list and bool(steps), "at least one execution step is required")
    step_ids=[]
    for step in steps:
        fields(step, {"id", "action"}, label="execution step")
        require(is_id(step["id"]) and type(step["action"]) is str and step["action"].strip(), "invalid execution step")
        step_ids.append(step["id"])
    unique(step_ids, "step IDs")
    require(type(execution["files_in_scope"]) is list, "files_in_scope must be a list")
    for path in execution["files_in_scope"]:
        safe_relative(path, "files_in_scope path")

    acceptance = doc["acceptance"]
    require(type(acceptance) is list and bool(acceptance), "at least one acceptance criterion is required")
    acc_ids=[]
    for item in acceptance:
        fields(item, {"id", "criterion", "verification"}, {"evidence_ids"}, "acceptance criterion")
        require(is_id(item["id"]), "invalid acceptance ID")
        require(type(item["criterion"]) is str and item["criterion"].strip(), "empty acceptance criterion")
        require(type(item["verification"]) is str and item["verification"].strip(), "missing verification method")
        refs=item.get("evidence_ids", [])
        require(type(refs) is list and all(is_id(x) for x in refs), "invalid acceptance evidence IDs")
        unique(refs, f"evidence references in {item['id']}")
        acc_ids.append(item["id"])
    unique(acc_ids, "acceptance IDs")

    fields(recovery, {"rollback_point", "strategy"}, label="recovery")
    require(type(recovery["rollback_point"]) is str and recovery["rollback_point"].strip(), "missing rollback point")
    require(type(recovery["strategy"]) is str and recovery["strategy"].strip(), "missing recovery strategy")
    require(doc["status"] in {"planned", "blocked", "in_progress", "implemented", "verified"}, "invalid task status")

    evidence=doc["evidence"]
    require(type(evidence) is list, "evidence must be a list")
    evidence_ids=[]
    for item in evidence:
        fields(item, {"id", "kind", "path", "sha256", "result", "method", "observed_at", "inputs"}, label="evidence")
        require(is_id(item["id"]), "invalid evidence ID")
        require(item["kind"] in {"static", "unit", "integration", "runtime", "visual", "audio", "device", "performance", "build", "human"}, "invalid evidence kind")
        safe_relative(item["path"], "evidence path")
        digest=item["sha256"]
        require(digest is None or is_hash(digest), "invalid evidence hash")
        require(item["result"] in {"pass", "fail", "blocked", "not_assessed"}, "invalid evidence result")
        if item["result"] == "pass":
            require(is_hash(digest), "passing evidence requires a SHA-256 hash")
        require(type(item["method"]) is str and item["method"].strip(), "missing evidence method")
        require(type(item["observed_at"]) is str and item["observed_at"].strip(), "missing evidence timestamp")
        inputs=item["inputs"]
        require(type(inputs) is list, "evidence inputs must be a list")
        input_paths=[]
        for source_input in inputs:
            fields(source_input, {"path", "sha256"}, label="evidence input")
            safe_relative(source_input["path"], "evidence input path")
            require(is_hash(source_input["sha256"]), "invalid evidence input hash")
            input_paths.append(source_input["path"])
        unique(input_paths, "evidence input paths")
        evidence_ids.append(item["id"])
    unique(evidence_ids, "evidence IDs")
    evidence_by_id={item["id"]: item for item in evidence}
    for item in acceptance:
        refs=item.get("evidence_ids", [])
        require(set(refs) <= set(evidence_ids), f"unknown evidence for {item['id']}")
    if doc["status"] == "verified":
        require(all(item.get("evidence_ids") for item in acceptance), "verified task requires evidence for every acceptance criterion")
        require(all(evidence_by_id[ref]["result"] == "pass" for item in acceptance for ref in item["evidence_ids"]), "verified task references non-passing evidence")

    deviations=doc["deviations"]
    require(type(deviations) is list, "deviations must be a list")
    deviation_ids=[]
    for item in deviations:
        fields(item, {"id", "source_unit_id", "expected", "observed", "impact", "disposition"}, label="deviation")
        require(is_id(item["id"]) and is_id(item["source_unit_id"]), "invalid deviation identity")
        if unit_ids:
            require(item["source_unit_id"] in unit_ids, "deviation references a unit outside the supplied design handoff")
        for key in ("expected", "observed", "impact"):
            require(type(item[key]) is str, f"invalid deviation {key}")
        require(item["disposition"] in {"fix_in_implementation", "return_to_GDD-Forge", "user_approval_required", "accepted_not_a_deviation"}, "invalid deviation disposition")
        if item["disposition"] == "return_to_GDD-Forge":
            require(source["authority"] == "GDD-Forge", "cannot route a non-GDD-Forge source deviation to GDD-Forge")
        deviation_ids.append(item["id"])
    unique(deviation_ids, "deviation IDs")

    return {"result":"PASS", "task_id":task["id"], "status":doc["status"], "acceptance_count":len(acceptance), "evidence_count":len(evidence), "deviation_count":len(deviations), "scope":"structure and references only; no code or runtime behavior executed"}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", type=Path)
    args=parser.parse_args()
    try:
        print(json.dumps(validate(json.loads(args.task.read_text(encoding="utf-8-sig"))), ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"result":"INVALID", "reason":str(exc)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
