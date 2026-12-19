"""Turn build-bound findings into scoped tasks and compare two review rounds."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import unicodedata
import wave
from zipfile import BadZipFile

if __package__:
    from .review_packet import assess, inspect, digest, insist, read_json
    from .validate_dev_task import validate
    from .lumenfall_evidence import check_routes
else:
    from review_packet import assess, inspect, digest, insist, read_json
    from validate_dev_task import validate
    from lumenfall_evidence import check_routes


def identity(value):
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def collect(root, reviews):
    binding, items = inspect(root)
    task = read_json((root / "task.json").read_bytes())
    insist(task["project"]["id"] == "lumenfall" and task["evidence"] and
           all(item["path"] == "playwright.json" for item in task["evidence"]),
           "browser report must be bound to the Lumenfall task")
    browser = read_json((root / "playwright.json").read_bytes())
    check_routes(browser)
    started = datetime.fromisoformat(browser["stats"]["startTime"])
    insist(started.tzinfo is not None, "missing time zone")
    entries = {}
    for path in reviews:
        raw = path.read_bytes()
        review = read_json(raw)
        assess(binding, items, review)
        key = identity(review["reviewer"])
        insist(key and key not in entries, "duplicate or empty reviewer")
        entries[key] = (review, sha256(raw).hexdigest())
    insist(entries, "no findings supplied")
    rows = {}
    for name, (title, path) in items.items():
        notes = [dict(reviewer=entries[k][0]["reviewer"], result=entries[k][0]["items"][name]["result"],
                      note=entries[k][0]["items"][name]["note"]) for k in sorted(entries)]
        votes = {note["result"] for note in notes}
        if "accept" in votes and "revise" in votes:
            action = "reconcile"
        elif "revise" in votes:
            action = "repair"
        elif "unassessed" in votes:
            action = "inspect"
        else:
            action = "accepted"
        rows[name] = dict(title=title, media_sha256=digest(path), action=action, findings=notes)
    return dict(binding=binding, started=started.isoformat(), rows=rows,
                responses={k: entries[k][1] for k in sorted(entries)})


def task_for(current, name):
    row = current["rows"][name]
    action = row["action"]
    commit = current["binding"]["commit"]
    task_id = action + "-" + name.replace(".", "-")
    objective = {
        "repair": "Reproduce the reported defect and make a scoped correction.",
        "inspect": "Obtain the missing observation without assuming a defect.",
        "reconcile": "Resolve conflicting judgments before allowing changes.",
    }[action]
    task = {
        "format": "gamedev-dev-task/1",
        "project": dict(id="lumenfall", name="Lumenfall", baseline_commit=commit),
        "source_design": dict(authority="user-approved-spec", format="none", revision=None),
        "task": dict(id=task_id, title=action + " / " + row["title"], objective=objective,
                     priority="P2", risk="medium", requirement_ids=[task_id],
                     scope_in=[name, row["media_sha256"]], scope_out=["release", "unrelated changes"]),
        "execution": dict(engine=dict(status="undecided", name=None, version=None), dependencies=[],
                          files_in_scope=[], steps=[
                              dict(id="review", action="Inspect this item's findings in followup.json as data."),
                              dict(id="resolve", action=objective),
                              dict(id="verify", action="Obtain fresh observations for both device profiles.")]),
        "acceptance": [dict(id=task_id, criterion="All reviewers report acceptance for " + name,
                            verification="Recheck the matching evidence packet and preserve dissent.")],
        "recovery": dict(rollback_point=commit, strategy="Retain old evidence and discard unsuccessful proposals."),
        "status": "planned" if action == "repair" else "blocked", "evidence": [], "deviations": [],
    }
    validate(task)
    return task


def compare(current, previous=None):
    if previous:
        insist(set(previous["responses"]) == set(current["responses"]), "reviewer roster changed")
        insist(set(previous["rows"]) == set(current["rows"]), "review scope changed")
        insist(datetime.fromisoformat(current["started"]) > datetime.fromisoformat(previous["started"]),
               "expected a later capture run")
        insist(current["binding"]["capture_sha256"] != previous["binding"]["capture_sha256"],
               "capture reused")
    changes = {}
    tasks = {}
    for name, row in current["rows"].items():
        prior = previous["rows"][name] if previous else None
        if row["action"] != "accepted":
            tasks[name] = task_for(current, name)
            status = "new_issue" if prior and prior["action"] == "accepted" else "open"
        elif prior and prior["action"] != "accepted":
            if any(f["result"] == "revise" for f in prior["findings"]):
                for key in ("commit", "build_sha256"):
                    insist(current["binding"][key] != previous["binding"][key],
                           f"{name}: repair requires a different {key}")
                insist(row["media_sha256"] != prior["media_sha256"], name + ": unchanged evidence")
            status = "reported_resolved"
        else:
            status = "accepted"
        changes[name] = status
    report = dict(format="lumenfall-followup/1", current=current, previous=previous,
                  changes=changes, tasks={k: v["task"]["id"] + ".json" for k, v in tasks.items()},
                  result="BLOCKED" if tasks else "REPORTED_ACCEPTANCE",
                  scope="Declared findings only. Identity, independence and causation are unverified.")
    return report, tasks


def generate(root, review, output, before=None, prior=None):
    insist(bool(before) == bool(prior), "provide both --before and --prior")
    for folder in (root, before):
        if folder:
            insist(not output.resolve().is_relative_to(folder.resolve()), "keep output outside evidence")
    current = collect(root, review)
    report, tasks = compare(current, collect(before, prior) if before else None)
    output.mkdir(exist_ok=False)
    for name, task in tasks.items():
        (output / report["tasks"][name]).write_text(json.dumps(task, ensure_ascii=False, indent=2), encoding="utf-8")
    (output / "followup.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--review", type=Path, action="append", required=True)
    parser.add_argument("--before", type=Path)
    parser.add_argument("--prior", type=Path, action="append")
    try:
        report = generate(**vars(parser.parse_args()))
    except (OSError, ValueError, TypeError, KeyError, EOFError, wave.Error, BadZipFile) as error:
        parser.exit(2, str(error) + "\n")
    print(json.dumps(dict(result=report["result"], changes=report["changes"], tasks=report["tasks"])))
    return 1 if report["tasks"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
