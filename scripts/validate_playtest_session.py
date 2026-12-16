"""Validate privacy-aware, evidence-bound playtest-session/1 records."""
import argparse
import json
import re
from datetime import datetime
from pathlib import Path


def insist(condition, message):
    if not condition:
        raise ValueError(message)


def obj(value, required, optional=(), label="object"):
    insist(type(value) is dict, label + " must be an object")
    required, allowed = set(required), set(required) | set(optional)
    missing, extra = required - set(value), set(value) - allowed
    insist(not missing and not extra,
           label + " fields missing=" + str(sorted(missing)) + " extra=" + str(sorted(extra)))


def text(value, label):
    insist(type(value) is str and value.strip(), label + " must be non-empty text")


def strings(value, label, minimum=0):
    insist(type(value) is list and len(value) >= minimum
           and all(type(item) is str and item.strip() for item in value),
           label + " must be a text list")


def timestamp(value, label):
    text(value, label)
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as error:
        raise ValueError(label + " must be ISO-8601") from error
    insist(parsed.tzinfo is not None, label + " must include a timezone")
    return parsed


def validate(data):
    obj(data, ("format", "session_id", "session_type", "project", "environment",
               "operator", "participant", "consent", "question", "started_at", "ended_at",
               "routes", "findings", "outcome", "summary", "limitations"), label="session")
    insist(data["format"] == "playtest-session/1", "unknown playtest session format")
    insist(re.fullmatch(r"[a-z0-9][a-z0-9-]{2,63}", data["session_id"]) is not None,
           "invalid session_id")
    kind = data["session_type"]
    insist(kind in ("agent_exploration", "internal_human", "external_human"),
           "unknown session_type")

    project = data["project"]
    obj(project, ("repository", "commit", "build_id"), label="project")
    text(project["repository"], "project.repository")
    insist(re.fullmatch(r"[0-9a-fA-F]{40}", str(project["commit"])) is not None,
           "project.commit must be a full 40-character SHA")
    text(project["build_id"], "project.build_id")

    env = data["environment"]
    obj(env, ("platform", "device", "os", "input", "locale", "accessibility_settings"),
        label="environment")
    for key in ("platform", "device", "os", "input", "locale"):
        text(env[key], "environment." + key)
    insist(type(env["accessibility_settings"]) is list
           and all(type(x) is str and x.strip() for x in env["accessibility_settings"]),
           "accessibility_settings must be a text list")

    operator = data["operator"]
    obj(operator, ("kind", "id"), label="operator")
    text(operator["id"], "operator.id")
    insist(operator["kind"] in ("agent", "team_member"), "unknown operator.kind")

    participant, consent = data["participant"], data["consent"]
    if kind == "agent_exploration":
        insist(operator["kind"] == "agent" and participant is None and consent is None,
               "agent exploration must not masquerade as a human participant session")
    elif kind == "internal_human":
        insist(operator["kind"] == "team_member" and participant is None,
               "internal human sessions use a team-member operator and no external participant record")
    else:
        insist(operator["kind"] == "team_member", "external human sessions require a team-member operator")
        obj(participant, ("pseudonym",), label="participant")
        insist(re.fullmatch(r"[A-Za-z0-9_-]{2,32}", str(participant["pseudonym"])) is not None,
               "participant must use a pseudonym, not identifying information")
        obj(consent, ("participation", "recording", "notice_version", "recording_refs"),
            label="consent")
        insist(consent["participation"] is True, "external participant consent is required")
        insist(type(consent["recording"]) is bool, "consent.recording must be boolean")
        text(consent["notice_version"], "consent.notice_version")
        strings(consent["recording_refs"], "consent.recording_refs")
        insist(consent["recording"] or not consent["recording_refs"],
               "recording references require recording consent")

    if kind == "internal_human" and consent is not None:
        obj(consent, ("participation", "recording", "notice_version", "recording_refs"),
            label="consent")
        insist(consent["participation"] is True and type(consent["recording"]) is bool,
               "internal consent flags are invalid")
        text(consent["notice_version"], "consent.notice_version")
        strings(consent["recording_refs"], "consent.recording_refs")
        insist(consent["recording"] or not consent["recording_refs"],
               "recording references require recording consent")

    text(data["question"], "question")
    started, ended = timestamp(data["started_at"], "started_at"), timestamp(data["ended_at"], "ended_at")
    insist(ended >= started, "ended_at precedes started_at")
    duration_ms = int((ended - started).total_seconds() * 1000)

    routes = data["routes"]
    insist(type(routes) is list and routes, "at least one route is required")
    route_map, step_count = {}, 0
    for route in routes:
        obj(route, ("id", "kind", "objective", "status", "steps"), label="route")
        text(route["id"], "route.id")
        insist(route["id"] not in route_map, "duplicate route id " + route["id"])
        insist(route["kind"] in ("normal", "alternate", "boundary", "recovery"),
               "unknown route kind")
        text(route["objective"], "route.objective")
        insist(route["status"] in ("complete", "partial", "blocked", "not_run"),
               "unknown route status")
        insist(type(route["steps"]) is list, "route.steps must be a list")
        if route["status"] == "not_run":
            insist(not route["steps"], "not_run routes cannot contain executed steps")
        else:
            insist(route["steps"], "executed route needs steps")
        seen_steps = set()
        for step in route["steps"]:
            obj(step, ("id", "action", "expected", "observed", "result", "timestamp_ms",
                       "evidence_refs"), label="step")
            text(step["id"], "step.id")
            insist(step["id"] not in seen_steps, "duplicate step id in route " + route["id"])
            seen_steps.add(step["id"])
            for key in ("action", "expected", "observed"):
                text(step[key], "step." + key)
            insist(step["result"] in ("pass", "fail", "blocked", "not_run"),
                   "unknown step result")
            offset = step["timestamp_ms"]
            insist(type(offset) is int and 0 <= offset <= duration_ms,
                   "step timestamp outside session")
            strings(step["evidence_refs"], "step.evidence_refs")
            step_count += 1
        route_map[route["id"]] = seen_steps

    findings = data["findings"]
    insist(type(findings) is list, "findings must be a list")
    finding_ids = set()
    for finding in findings:
        obj(finding, ("id", "route_id", "step_id", "severity", "expected", "observed",
                      "repro_steps", "frequency", "evidence_refs", "diagnosis_hypothesis"),
            label="finding")
        text(finding["id"], "finding.id")
        insist(finding["id"] not in finding_ids, "duplicate finding id")
        finding_ids.add(finding["id"])
        route_id, step_id = finding["route_id"], finding["step_id"]
        insist(route_id in route_map and step_id in route_map[route_id],
               "finding must reference an observed route step")
        insist(finding["severity"] in ("critical", "high", "medium", "low"),
               "unknown finding severity")
        text(finding["expected"], "finding.expected")
        text(finding["observed"], "finding.observed")
        strings(finding["repro_steps"], "finding.repro_steps", minimum=1)
        insist(finding["frequency"] in ("once", "intermittent", "repeatable", "unknown"),
               "unknown finding frequency")
        strings(finding["evidence_refs"], "finding.evidence_refs", minimum=1)
        hypothesis = finding["diagnosis_hypothesis"]
        insist(hypothesis is None or (type(hypothesis) is str and hypothesis.strip()),
               "diagnosis_hypothesis must be null or non-empty text")

    outcome = data["outcome"]
    insist(outcome in ("complete", "partial", "blocked"), "unknown session outcome")
    if outcome == "complete":
        insist(all(route["status"] == "complete" for route in routes),
               "complete outcome requires every planned route to be completed")
    if outcome == "blocked":
        insist(any(route["status"] == "blocked" for route in routes),
               "blocked outcome requires a blocked route")
    text(data["summary"], "summary")
    strings(data["limitations"], "limitations")
    return {
        "result": "PASS",
        "format": data["format"],
        "session_type": kind,
        "routes": len(routes),
        "steps": step_count,
        "findings": len(findings),
        "outcome": outcome,
        "scope": "record structure and evidence references only; does not authenticate a play session or infer human sentiment",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(validate(data), ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as error:
        parser.exit(2, "CHECK: " + str(error) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
