"""Try isolated, single-hunk reversions against the unchanged Chromium suite."""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

if __package__:
    from .lumenfall_evidence import ASSETS, check_routes, save
    from .lumenfall_recheck import diagnose
else:
    from lumenfall_evidence import ASSETS, check_routes, save
    from lumenfall_recheck import diagnose

ROOT = Path(__file__).resolve().parents[1]
GAME = Path("showcase/lumenfall")
MAX_CHANGES = 4


def candidates(good, bad):
    a, b = good.splitlines(True), bad.splitlines(True)
    changes = [op for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
               if op[0] != "equal"]
    if not 1 <= len(changes) <= MAX_CHANGES:
        raise ValueError("expected one to four changed blocks")
    for _, i, j, k, end in changes:
        yield k + 1, "".join(b[:k] + a[i:j] + b[end:])


def browser(source, target):
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".repair-") as tmp:
        work = Path(tmp)
        for path in [GAME / name for name in ASSETS] + [
                Path("tests/browser/lumenfall.spec.js"), Path("playwright.config.js"), Path("package.json")]:
            (work / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, work / path)
        (work / GAME / "game.js").write_bytes(source.encode())
        cmd = ["node", str(ROOT / "node_modules/@playwright/test/cli.js"), "test",
               "--retries=0", "--workers=1"]
        with target.with_suffix(".log").open("xb") as log:
            run = subprocess.run(cmd, cwd=work, env=dict(os.environ, CI="true"),
                                 stdout=log, stderr=subprocess.STDOUT, timeout=140)
        report = work / "test-results/evidence/playwright.json"
        if not report.is_file():
            raise ValueError("missing browser report")
        shutil.copyfile(report, target)
        data = json.loads(target.read_bytes())
        rows = diagnose(data)
        if run.returncode == 0:
            check_routes(data)
            return []
        failed = sorted(key for key, row in rows.items() if row["status"] == "failure")
        if (run.returncode != 1 or data["errors"] or not failed or
                data["stats"]["unexpected"] != len(failed) or
                any(row["status"] not in ("pass", "failure") for row in rows.values())):
            raise ValueError("inconclusive browser failure")
        return failed


def repair(good, bad, out, run=browser):
    options = list(candidates(good, bad))
    out.mkdir(parents=True, exist_ok=False)
    failed = run(bad, out / "before.json")
    if not failed:
        raise ValueError("no reproduced failure")
    if run(good, out / "baseline.json"):
        raise ValueError("baseline fails the current suite")
    trials = []
    passing = []
    for number, (line, candidate) in enumerate(options):
        remaining = run(candidate, out / f"trial-{number}.json")
        trials.append(dict(line=line, failures=remaining))
        if not remaining:
            passing.append(candidate)
    plan = dict(failures=failed, trials=trials, result="BLOCKED",
                original_sha256=hashlib.sha256(bad.encode()).hexdigest(),
                baseline_sha256=hashlib.sha256(good.encode()).hexdigest())
    save(out / "plan.json", plan)
    if len(passing) != 1:
        raise ValueError("no unique passing repair")
    fixed = passing[0]
    if run(fixed, out / "recheck.json"):
        raise ValueError("repair failed independent rerun")
    patch = "".join(difflib.unified_diff(bad.splitlines(True), fixed.splitlines(True),
                    "a/showcase/lumenfall/game.js", "b/showcase/lumenfall/game.js"))
    (out / "candidate.patch").write_bytes(patch.encode())
    (out / "game.js").write_bytes(fixed.encode())
    plan.update(result="RECHECK_PASSED", candidate_sha256=hashlib.sha256(fixed.encode()).hexdigest())
    save(out / "plan.json", plan)
    return plan


def drill():
    good = (ROOT / GAME / "game.js").read_bytes().decode()
    marker = 'if (key === "escape")'
    if good.count(marker) != 1:
        raise ValueError("pause binding changed, review the drill")
    extra = "// Independent edit retained by the repair exercise.\n"
    bad = extra + good.replace(marker, 'if (key === "never-pause")')
    out = ROOT / "test-results/repair"
    plan = repair(good, bad, out)
    if plan["failures"] != ["desktop-pause"] or (out / "game.js").read_bytes() != (extra + good).encode():
        raise ValueError("unexpected repair scope")
    print("Chromium repair drill PASS", json.dumps(plan))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("good", type=Path)
    parser.add_argument("broken", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print(json.dumps(repair(args.good.read_bytes().decode(), args.broken.read_bytes().decode(), args.output)))
