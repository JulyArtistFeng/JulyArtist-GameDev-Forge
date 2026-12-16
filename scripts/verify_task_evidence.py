#!/usr/bin/env python3
"""Check task evidence bytes against an independently selected revision and build."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat

if __package__:
    from .validate_dev_task import is_hash, require, validate
else:
    from validate_dev_task import is_hash, require, validate


def unique_keys(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def read_json(data):
    return json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_keys)


def file_at(root, name):
    # validate() has already checked canonical relative POSIX paths.
    path = root
    for part in PurePosixPath(name).parts:
        require(not part.endswith((" ", ".")), "ambiguous path component")
        path = path / part
        info = path.lstat()
        require(not stat.S_ISLNK(info.st_mode) and
                not getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
                "link or reparse point")
    require(path.is_file() and path.stat().st_size, "missing or empty file")
    return path


def verify(raw, root, commit, build):
    doc = read_json(raw)
    task = validate(doc)
    require(re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", commit)
            and commit.strip("0"), "expected full commit SHA")
    require(is_hash(build), "expected build SHA-256")
    root = root.resolve(strict=True)
    require(root.is_dir(), "expected evidence directory")
    checks = {}
    for item in doc["evidence"]:
        errors = []
        inputs = {entry["path"]: entry["sha256"] for entry in item["inputs"]}
        if item["result"] != "pass":
            errors.append("reported " + item["result"])
        if "revision.json" not in inputs or build not in inputs.values():
            errors.append("missing revision or build input")
        if item["path"] in inputs or item["sha256"] in inputs.values():
            errors.append("artifact reused as input")
        for entry in [item, *item["inputs"]]:
            name = entry["path"]
            try:
                path = file_at(root, name)
                if name == "revision.json":
                    require(path.stat().st_size <= 16384, "oversized revision")
                    data = path.read_bytes()
                    require(read_json(data) == {"commit": commit, "build_sha256": build},
                            "revision mismatch")
                    digest = hashlib.sha256(data).hexdigest()
                    require(digest != build, "revision reused as build")
                else:
                    with path.open("rb") as stream:
                        digest = hashlib.file_digest(stream, "sha256").hexdigest()
                require(digest == entry["sha256"], "hash mismatch")
            except (OSError, ValueError, RecursionError):
                errors.append("missing, unsafe or mismatched: " + name)
        checks[item["id"]] = {"kind": item["kind"], "errors": errors}
    criteria = {}
    for criterion in doc["acceptance"]:
        refs = criterion.get("evidence_ids", [])
        ok = bool(refs) and all(not checks[key]["errors"] for key in refs)
        criteria[criterion["id"]] = {"result": "PASS" if ok else "BLOCKED", "evidence": refs}
    passed = all(row["result"] == "PASS" for row in criteria.values())
    passed = passed and all(not row["errors"] for row in checks.values())
    return {"format": "gamedev-verification-ledger/1", "task_id": task["task_id"],
            "task_sha256": hashlib.sha256(raw).hexdigest(), "commit": commit,
            "build_sha256": build, "criteria": criteria, "checks": checks,
            "result": "PASS" if passed else "BLOCKED",
            "scope": "file integrity and declared coverage only"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--build-sha256", required=True)
    args = parser.parse_args()
    try:
        report = verify(args.task.read_bytes(), args.root, args.commit, args.build_sha256)
    except (OSError, ValueError, TypeError, KeyError, RecursionError, RuntimeError) as exc:
        print(json.dumps({"result": "INVALID", "reason": str(exc)}))
        return 2
    print(json.dumps(report, sort_keys=True, indent=2))
    return 0 if report["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
