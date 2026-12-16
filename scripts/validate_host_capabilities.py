#!/usr/bin/env python3
"""Validate a gamedev-host-capabilities/1 registry snapshot."""
import argparse
import json
import re
from pathlib import Path

ID = re.compile(r"^[a-z][a-z0-9-]{0,63}$")
CATEGORIES = {"coding","engine_runtime","image_generation","image_editing","audio_generation","audio_playback","video_generation","three_d_generation","ui_design","browser_automation","gameplay_capture","device_testing","packaging","version_control","model_selection","subagents","worktrees","other"}
STATUSES = {"available","limited","blocked","not_assessed"}
COSTS = {"free","included","quota_limited","paid","unknown"}
DATA = {"local_only","external_user_authorized","external_required","unknown"}
VERIFICATION = {"discovered","schema_inspected","invoked","output_verified","runtime_verified","human_reviewed","not_assessed"}
EVIDENCE_LEVELS = {"invoked","output_verified","runtime_verified","human_reviewed"}


def fields(value, expected, label):
    if type(value) is not dict or set(value) != set(expected):
        missing = sorted(set(expected) - set(value)) if type(value) is dict else sorted(expected)
        extra = sorted(set(value) - set(expected)) if type(value) is dict else []
        raise ValueError(f"{label} fields mismatch: missing={missing}, unexpected={extra}")


def validate(doc):
    fields(doc, {"format","host","capabilities"}, "registry")
    if doc["format"] != "gamedev-host-capabilities/1":
        raise ValueError("unsupported capability registry format")
    host = doc["host"]
    fields(host, {"name","version","model","model_version","inspected_at"}, "host")
    if type(host["name"]) is not str or not host["name"].strip():
        raise ValueError("host name is required")
    for key in ("version","model","model_version"):
        if host[key] is not None and (type(host[key]) is not str or not host[key].strip()):
            raise ValueError(f"invalid host {key}")
    if type(host["inspected_at"]) is not str or not host["inspected_at"].strip():
        raise ValueError("inspection timestamp is required")
    capabilities = doc["capabilities"]
    if type(capabilities) is not list:
        raise ValueError("capabilities must be an array")
    seen = set()
    for item in capabilities:
        fields(item, {"id","category","status","provider","tool_name","prerequisite_skills","version","cost","data_handling","limitations","verification","evidence_refs","notes"}, "capability")
        if type(item["id"]) is not str or not ID.fullmatch(item["id"]) or item["id"] in seen:
            raise ValueError("invalid or duplicate capability id")
        seen.add(item["id"])
        if item["category"] not in CATEGORIES or item["status"] not in STATUSES:
            raise ValueError(f"{item['id']}: invalid category or status")
        for key in ("provider","tool_name","version"):
            if item[key] is not None and (type(item[key]) is not str or not item[key].strip()):
                raise ValueError(f"{item['id']}: invalid {key}")
        if item["status"] in {"available","limited"} and not (item["provider"] or item["tool_name"]):
            raise ValueError(f"{item['id']}: available/limited capability requires a discovered provider or tool")
        if type(item["prerequisite_skills"]) is not list or not all(type(x) is str and x.strip() for x in item["prerequisite_skills"]):
            raise ValueError(f"{item['id']}: invalid prerequisite skills")
        cost = item["cost"]
        fields(cost, {"class","notes"}, f"{item['id']} cost")
        if cost["class"] not in COSTS or type(cost["notes"]) is not str:
            raise ValueError(f"{item['id']}: invalid cost declaration")
        data = item["data_handling"]
        fields(data, {"class","notes"}, f"{item['id']} data handling")
        if data["class"] not in DATA or type(data["notes"]) is not str:
            raise ValueError(f"{item['id']}: invalid data handling declaration")
        if data["class"] == "external_required" and not data["notes"].strip():
            raise ValueError(f"{item['id']}: external data flow requires a note")
        for key in ("limitations","evidence_refs"):
            if type(item[key]) is not list or not all(type(x) is str and x.strip() for x in item[key]):
                raise ValueError(f"{item['id']}: invalid {key}")
        if item["verification"] not in VERIFICATION:
            raise ValueError(f"{item['id']}: invalid verification level")
        if item["verification"] in EVIDENCE_LEVELS and not item["evidence_refs"]:
            raise ValueError(f"{item['id']}: {item['verification']} requires evidence references")
        if type(item["notes"]) is not str:
            raise ValueError(f"{item['id']}: notes must be a string")
    return {"result":"PASS","capabilities":len(capabilities),"available":sum(x["status"]=="available" for x in capabilities),"limited":sum(x["status"]=="limited" for x in capabilities),"blocked":sum(x["status"]=="blocked" for x in capabilities),"not_assessed":sum(x["status"]=="not_assessed" for x in capabilities),"scope":"registry structure only; does not inspect the current host"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    args = parser.parse_args()
    try:
        result = validate(json.loads(args.registry.read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"result":"INVALID","reason":str(error)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
