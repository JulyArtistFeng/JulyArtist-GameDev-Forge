"""Diagnose named browser routes and compare two retained evidence directories."""
import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import sys

if __package__:
    from .lumenfall_evidence import ROUTES, main as package_run, reference, save, verify
else:
    from lumenfall_evidence import ROUTES, main as package_run, reference, save, verify


def diagnose(report):
    routes = {}
    for route, (project, title) in ROUTES.items():
        matches = [(spec, test) for suite in report["suites"] if suite["file"] == "lumenfall.spec.js"
                   for spec in suite["specs"] if spec["title"] == title
                   for test in spec["tests"] if test["projectName"] == project]
        row = routes[route] = {"project": project, "title": title}
        if len(matches) != 1:
            row["status"] = "duplicate" if matches else "missing"
            continue
        spec, test = matches[0]
        results = test["results"]
        attempts = [result["status"] for result in results]
        row["attempts"] = attempts
        row["line"] = spec.get("line")
        row["attachments"] = sorted({a["name"] for r in results for a in r.get("attachments", [])})
        if test["expectedStatus"] != "passed" or not attempts or "skipped" in attempts:
            row["status"] = "excluded"
        elif attempts == ["passed"] and test["status"] == "expected":
            row["status"] = "pass"
        elif attempts[-1] == "passed" and len(attempts) > 1:
            row["status"] = "retry"
        elif all(a in ("failed", "timedOut") for a in attempts):
            row["status"] = "failure"
        else:
            row["status"] = "inconclusive"
    return routes


def record(root, commit, suite_hash, exit_code):
    path = root / "playwright.json"
    report = json.loads(path.read_bytes())
    routes = diagnose(report)
    save(root / "diagnosis.json", dict(commit=commit, suite_sha256=suite_hash, exit_code=exit_code,
                                      report=reference(path), routes=routes))
    for route, row in routes.items():
        print(f"{route} {row['status']} lumenfall.spec.js line={row.get('line')}")


def read_run(root):
    meta = json.loads((root / "diagnosis.json").read_bytes())
    path = root / "playwright.json"
    report = json.loads(path.read_bytes())
    if meta["report"] != reference(path) or meta["routes"] != diagnose(report):
        raise ValueError("diagnosis does not match browser report")
    return meta, report


def compare(before, after):
    old, original = read_run(before)
    new, current = read_run(after)
    failed = [key for key, row in old["routes"].items() if row["status"] == "failure"]
    if original["errors"] or not failed or old["exit_code"] == 0:
        raise ValueError("no isolated failing browser route")
    if datetime.fromisoformat(original["stats"]["startTime"]) >= datetime.fromisoformat(current["stats"]["startTime"]):
        raise ValueError("recheck must be newer than the failed run")
    if old["commit"] == new["commit"] or old["suite_sha256"] != new["suite_sha256"]:
        raise ValueError("need a different revision with the same browser suite")
    if new["exit_code"] != 0 or any(r["status"] != "pass" for r in new["routes"].values()):
        raise ValueError("required routes did not all pass on first attempt")
    if current["errors"] or current["stats"]["unexpected"] or current["stats"]["flaky"]:
        raise ValueError("recheck contains errors or flaky results")
    ledger = json.loads((after / "ledger.json").read_bytes())
    task = (after / "task.json").read_bytes()
    actual = verify(task, after, new["commit"], reference(after / "lumenfall.zip")["sha256"])
    if actual != ledger or actual["result"] != "PASS" or set(actual["criteria"]) != set(ROUTES):
        raise ValueError("recheck evidence mismatch")
    if any(item["path"] != "playwright.json" for item in json.loads(task)["evidence"]):
        raise ValueError("unexpected browser report path")
    return dict(result="RECHECK_PASSED", routes=failed, before=old["commit"], after=new["commit"],
                scope="observed recovery only, not root-cause confirmation")


def run_browser(args, workspace=Path(".")):
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return subprocess.call(["node", "node_modules/@playwright/test/cli.js", "test", *args])
    root = workspace / "test-results/evidence"
    if (root / "playwright.json").exists():
        raise ValueError("use a fresh CI checkout")
    suite = hashlib.sha256()
    for path in ("tests/browser/lumenfall.spec.js", "playwright.config.js", "package.json"):
        suite.update(hashlib.sha256((workspace / path).read_bytes()).digest())
    code = subprocess.call(["node", "node_modules/@playwright/test/cli.js", "test", *args])
    if not (root / "playwright.json").is_file():
        return code or 1
    record(root, os.environ["GITHUB_SHA"], suite.hexdigest(), code)
    if code == 0:
        package_run()
        subprocess.run(["node", "scripts/lumenfall_capture.cjs"], check=True, timeout=100)
        subprocess.run([sys.executable, "scripts/review_packet.py", str(root)], check=True)
        with tempfile.TemporaryDirectory() as directory:
            response = Path(directory) / "findings.json"
            output = Path(directory) / "tasks"
            subprocess.run(["node", "scripts/test_review_page.cjs", str(response)], check=True, timeout=90)
            followup = subprocess.run([sys.executable, "scripts/review_followup.py", str(root),
                                       str(output), "--review", str(response)], timeout=60)
            if followup.returncode != 1 or len(list(output.glob("inspect-*.json"))) != 12:
                raise ValueError("expected twelve unresolved fixture tasks")
            print("Review follow-up verified: 12 inspection tasks, no approval")
        if __package__:
            from .lumenfall_repair import drill
        else:
            from lumenfall_repair import drill
        drill()
    return code


def main():
    try:
        if sys.argv[1:2] == ["--run"]:
            return run_browser(sys.argv[2:])
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("before", type=Path)
        parser.add_argument("after", type=Path)
        args = parser.parse_args()
        print(json.dumps(compare(args.before, args.after)))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps(dict(result="BLOCKED", reason=str(error))))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
