"""Attach a verified, replayable evidence bundle to the existing browser CI job."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
from zipfile import ZipFile, ZipInfo

if __package__:
    from .verify_task_evidence import verify
else:
    from verify_task_evidence import verify

ROUTES = {
    "desktop-journey": ("desktop-chromium", "desktop player can complete the echo-to-beacon journey"),
    "desktop-pause": ("desktop-chromium", "desktop pause and resume preserve the active journey"),
    "mobile-touch": ("mobile-chromium", "mobile touch controls move the player and trigger an action"),
}
ASSETS = ("index.html", "styles.css", "game.js")


def check_routes(report):
    if report["errors"] or report["stats"]["unexpected"] or report["stats"]["flaky"]:
        raise ValueError("browser run contains errors or flaky results")
    found = set()
    for suite in report["suites"]:
        if suite["file"] != "lumenfall.spec.js":
            continue
        for spec in suite["specs"]:
            for test in spec["tests"]:
                key = (test["projectName"], spec["title"])
                if key not in ROUTES.values():
                    continue
                if (key in found or test["status"] != "expected" or
                        test["expectedStatus"] != "passed" or
                        [r["status"] for r in test["results"]] != ["passed"]):
                    raise ValueError(f"invalid or repeated route: {key}")
                found.add(key)
    if found != set(ROUTES.values()):
        raise ValueError(f"missing routes: {sorted(set(ROUTES.values()) - found)}")


def save(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def reference(path):
    return {"path": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def bundle(root, assets, commit):
    report_path = root / "playwright.json"
    report = json.loads(report_path.read_bytes())
    check_routes(report)
    build = root / "lumenfall.zip"
    with ZipFile(build, "x") as archive:
        for name in ASSETS:
            archive.writestr(ZipInfo(name), (assets / name).read_bytes())
    digest = reference(build)["sha256"]
    revision = root / "revision.json"
    save(revision, {"commit": commit, "build_sha256": digest})
    criteria, evidence = [], []
    for route, (project, title) in ROUTES.items():
        criteria.append(dict(id=route, criterion=title, verification=project, evidence_ids=[route]))
        evidence.append(dict(id=route, kind="runtime", result="pass", method=f"{project}: {title}",
                             observed_at=report["stats"]["startTime"], **reference(report_path),
                             inputs=[reference(build), reference(revision)]))
    task = {
        "format": "gamedev-dev-task/1",
        "project": dict(id="lumenfall", name="Lumenfall", baseline_commit=commit),
        "source_design": dict(authority="user-approved-spec", format="none", revision=None),
        "task": dict(id="browser-smoke", title="Lumenfall browser smoke", priority="P1",
                     objective="Exercise the browser routes", risk="low", requirement_ids=list(ROUTES),
                     scope_in=["Chromium"], scope_out=["physical devices", "human review"]),
        "execution": dict(engine=dict(status="undecided", name=None, version=None),
                          dependencies=["playwright"], files_in_scope=[],
                          steps=[dict(id="browser", action="npm run test:browser")]),
        "acceptance": criteria, "evidence": evidence, "deviations": [], "status": "implemented",
        "recovery": dict(rollback_point=commit, strategy="Discard diagnostics and rerun checkout"),
    }
    task_path = root / "task.json"
    save(task_path, task)
    ledger = verify(task_path.read_bytes(), root, commit, digest)
    save(root / "ledger.json", ledger)
    if ledger["result"] != "PASS":
        raise ValueError(ledger)
    return ledger


def main():
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if commit != os.environ["GITHUB_SHA"]:
        raise ValueError("checkout differs from Actions revision")
    assets = Path("showcase/lumenfall")
    for name in ASSETS:
        path = assets / name
        if path.read_bytes() != subprocess.check_output(["git", "show", f"HEAD:{path.as_posix()}"]):
            raise ValueError(f"asset differs from checkout: {name}")
    ledger = bundle(Path("test-results/evidence"), assets, commit)
    print(f"Lumenfall evidence PASS routes={len(ROUTES)} commit={commit} build_sha256={ledger['build_sha256']}")


if __name__ == "__main__":
    main()
