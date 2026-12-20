"""Measure deterministic build workers, never agent or human performance."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import statistics
import subprocess
import sys
import tempfile
import time

from coordinate import baseline, coordinate, digest, dump, require

ROOT = Path(__file__).resolve().parents[1]
COMMON = ["scripts/build_tideway.py", "examples/tideway.json", "recipes/tideway/game.html"]
WORKERS = {
    "puzzle": {"read": COMMON, "write": ["game/index.html", "game/build.json", "game/brief.json"]},
    "studio": {"read": COMMON + ["scripts/build_studio.py", "studio/editor.html",
                                "showcase/lumenfall/index.html", "showcase/lumenfall/styles.css",
                                "showcase/lumenfall/game.js"], "write": ["studio.html"]},
}
COMMANDS = {"puzzle": ["scripts/build_tideway.py", "game"],
            "studio": ["scripts/build_studio.py", "studio.html"]}


def run(root, order, folder, parallel):
    start = time.monotonic_ns()
    coordinate("prepare", root, order, folder)

    def worker(role):
        before = time.monotonic_ns()
        subprocess.run([sys.executable, "-B", *COMMANDS[role]], check=True, timeout=90,
                       cwd=folder / "workers" / role, stdout=subprocess.PIPE)
        return [before-start, time.monotonic_ns()-start]

    with ThreadPoolExecutor(max_workers=2 if parallel else 1) as pool:
        times = dict(zip(WORKERS, pool.map(worker, WORKERS)))
    receipt = coordinate("collect", root, order, folder)
    coordinate("verify", root, order, folder)
    overlap = max(0, min(v[1] for v in times.values())-max(v[0] for v in times.values()))
    return dict(elapsed_ms=(time.monotonic_ns()-start)/1e6, windows_ns=times, overlap_ms=overlap/1e6,
                candidate=receipt["candidate"], files=receipt["files"])


def trial(root, out):
    out.mkdir()
    order = {"base": baseline(root), "workers": WORKERS}
    (out/"order.json").write_bytes(dump(order))
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(3):
            row = {}
            for mode in (["serial", "parallel"] if i % 2 == 0 else ["parallel", "serial"]):
                folder = Path(tmp) / (mode+str(i))
                row[mode] = run(root, order, folder, mode == "parallel")
                (out/(mode+str(i)+".json")).write_bytes(dump(row[mode]))
            rows.append(row)
    require(len({entry["candidate"] for row in rows for entry in row.values()}) == 1, "different outputs")
    return dict(base=order["base"], pairs=rows, median_ms={
        mode: statistics.median(row[mode]["elapsed_ms"] for row in rows) for mode in rows[0]},
        scope="Trusted Python subprocesses only. No model, human or host independence measurement.")


if __name__ == "__main__":
    # CI diagnostics may already exist. Only committed files enter this disposable checkout.
    expected = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip()
    output = ROOT / "test-results"
    with tempfile.TemporaryDirectory() as tmp:
        checkout = Path(tmp) / "project"
        subprocess.run(["git", "clone", "--quiet", "--no-local", "--no-checkout", str(ROOT),
                        str(checkout)], check=True, timeout=90)
        subprocess.run(["git", "checkout", "--quiet", "--detach", expected], cwd=checkout, check=True)
        require(baseline(checkout) == expected, "checkout mismatch")
        report = trial(checkout, output/"coordination")
    files = report["pairs"][0]["serial"]["files"]
    for key, tested in [("game/index.html", "tideway/index.html"), ("studio.html", "studio/studio.html")]:
        require(files[key] == digest((output/tested).read_bytes()), "browser build mismatch: " + key)
    (output/"coordination"/"result.json").write_bytes(dump(report))
    print("Coordination PASS", expected, report["median_ms"],
          "parallel overlap ms", [r["parallel"]["overlap_ms"] for r in report["pairs"]])
