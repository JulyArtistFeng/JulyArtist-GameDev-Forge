"""Audit visual-targets/1 or compare measured runtime frames. Python 3.10+.

Read-only. SHA-256 binds bytes, not authorship. The caller selects states and
measures geometry. Neither taste nor playability can be inferred from a pass.
"""
import argparse
import hashlib
import json
import math
import struct
from pathlib import Path
import zlib


def insist(test, message):
    if not test:
        raise ValueError(message)


def words(row, keys):
    insist(isinstance(row, dict), "expected object")
    for key in keys.split():
        insist(isinstance(row.get(key), str) and row[key].strip(), "missing text " + key)


def number(v):
    return type(v) in (float, int) and 0 <= v < 1e9 and math.isfinite(v)


def sequence(row, key):
    arr = row.get(key)
    insist(isinstance(arr, list) and arr, "missing nonempty list " + key)
    return arr


def unique(rows, kind):
    by_id = {}
    for row in rows:
        words(row, "id")
        key = row["id"]
        insist(key not in by_id, "duplicate " + kind + " " + key)
        by_id[key] = row
    return by_id


def describe(path):
    """Check container, CRC and basic bounds. Actual viewing is still required."""
    path = Path(path)
    insist(path.is_file() and path.stat().st_size <= 64 * 1024 * 1024,
           "missing or oversized file " + path.name)
    buf = path.read_bytes()
    insist(buf[:8] == b"\x89PNG\r\n\x1a\n", "expected PNG " + path.name)
    start, payload, end = 8, 0, False
    w = h = 0
    while start + 12 <= len(buf):
        n, tag = struct.unpack_from(">I4s", buf, start)
        stop = start + 8 + n
        insist(stop + 4 <= len(buf), "truncated PNG chunk")
        check = struct.unpack_from(">I", buf, stop)[0]
        insist(zlib.crc32(buf[start+4:stop]) == check, "PNG CRC mismatch")
        if start == 8:
            insist(tag == b"IHDR" and n == 13, "invalid IHDR")
            w, h = struct.unpack_from(">II", buf, start + 8)
        elif tag == b"IDAT":
            payload += n
        elif tag == b"IEND":
            end = n == 0 and stop + 4 == len(buf)
            break
        start = stop + 4
    insist(payload and end and 0 < w * h <= 120_000_000 and min(w, h) > 0,
           "incomplete PNG or invalid dimensions")
    return {"sha256": hashlib.sha256(buf).hexdigest(), "pixels": [w, h]}


def picture(row, root):
    words(row, "png sha256")
    name = Path(row["png"])
    file = (root / name).resolve()
    insist(not name.anchor and file.is_relative_to(root.resolve()), "unsafe image path")
    actual = describe(file)
    insist(actual["sha256"] == row["sha256"], "image changed " + str(name))
    return actual["pixels"]


def load(path):
    def no_repeat(items):
        result = dict(items)
        insist(len(result) == len(items), "duplicate JSON keys")
        return result
    value = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=no_repeat)
    insist(isinstance(value, dict), "expected root object")
    return value


def capacity_cases(row):
    spec = row.get("collection")
    if spec is None:
        return []
    words(spec, "basis overflow control")
    default = spec.get("initial")
    high = spec.get("maximum")
    visible = spec.get("visible")
    insist(all(type(n) is int and 0 < n <= 10**7 for n in (default, high, visible))
           and default <= high, "invalid collection limits")
    mode = spec["overflow"]
    insist(mode in ("pages", "scroll", "fixed"), "unknown overflow mode")
    insist(mode != "fixed" or visible >= high, "layout only fits the sample")
    return sorted({n for n in [0, 1, visible-1, visible, visible+1, default, high]
                   if 0 <= n <= high})


def audit(path, runtime=None):
    path = Path(path)
    target = load(path)
    words(target, "revision scope direction")
    insist(target.get("format") == "visual-targets/1", "unknown target version")
    expected = sequence(target, "required")
    insist(all(isinstance(k, str) and k.strip() for k in expected), "invalid state id")
    states = unique(sequence(target, "screens"), "state")
    insist(len(expected) == len(set(expected)) and set(expected) == set(states),
           "required states disagree with targets")
    sources = set()
    for key, row in states.items():
        words(row, "intent action source type icons interface review")
        capacity_cases(row)
        size = picture(row, path.parent)
        sources.add(row["sha256"])
        canvas = row.get("canvas")
        insist(isinstance(canvas, list) and len(canvas) == 2 and
               all(type(v) is int and 0 < v <= 65535 for v in canvas), key + " canvas")
        x, y, w, h = row.get("crop", [0, 0, *size])
        insist(all(type(v) is int and v >= 0 for v in (x, y, w, h)) and w and h and
               x+w <= size[0] and y+h <= size[1], key + " invalid crop")
        insist(abs(w*canvas[1]/(h*canvas[0])-1) <= .04, key + " target aspect")
        dims = row.get("metrics")
        insist(isinstance(dims, dict) and dims, key + " needs measurements")
        for metric, pair in dims.items():
            insist(metric.strip() and isinstance(pair, list) and len(pair) == 2 and
                   all(number(v) for v in pair), key + " invalid " + metric)
    if not runtime:
        return {"screens": len(states), "stage": "targets only"}
    runtime = Path(runtime)
    report = load(runtime)
    words(report, "build")
    insist(report.get("format") == "visual-review/1" and
           report.get("targets_sha256") == hashlib.sha256(path.read_bytes()).hexdigest(),
           "wrong review version or stale target revision")
    shots = unique(sequence(report, "screens"), "capture")
    insist(set(shots) == set(states), "incomplete comparison")
    seen = set()
    for key, row in shots.items():
        words(row, "route input observation")
        w, h = picture(row, runtime.parent)
        digest = row["sha256"]
        insist(digest not in sources and digest not in seen, key + " reused image")
        seen.add(digest)
        ref = states[key]
        demand = capacity_cases(ref)
        if demand:
            limits = row.get("counts")
            insist(isinstance(limits, list) and all(type(n) is int and n >= 0 for n in limits)
                   and set(demand) <= set(limits), key + " test these occupancies " + str(demand))
            words(row, "boundary_evidence")
        cw, ch = ref["canvas"]
        insist(abs(w*ch/(h*cw)-1) <= .04, key + " compare the same viewport")
        measured = row.get("measured")
        insist(isinstance(measured, dict) and set(measured) == set(ref["metrics"]),
               key + " incomplete measurement")
        for metric, value in measured.items():
            aim, tolerance = ref["metrics"][metric]
            insist(number(value) and abs(value-aim) <= tolerance,
                   f"{key}.{metric}: {value} outside {aim} +/- {tolerance}")
        insist(row.get("verdict") == "reviewed", key + " review outstanding")
    return {"screens": len(states), "stage": "reported geometry", "build": report["build"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--describe", action="store_true", help="print PNG digest and size")
    args = parser.parse_args()
    try:
        print(json.dumps(describe(args.file) if args.describe else audit(args.file, args.review)))
    except (ValueError, OSError, TypeError, OverflowError, struct.error) as error:
        parser.exit(1, "CHECK: " + str(error) + "\n")
