"""Record, verify or reopen a committed project checkpoint without resetting the source."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

if __package__:
    from .audit_project_baseline import audit
    from .validate_project_state import GATES, validate
    from .verify_task_evidence import file_at, read_json
else:
    from audit_project_baseline import audit
    from validate_project_state import GATES, validate
    from verify_task_evidence import file_at, read_json

STATE = ".gamedev-forge/project.json"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], timeout=90)


def clean_head(root):
    info = audit(root)
    if not info["safety"]["can_create_worktree"]:
        raise ValueError(info["safety"]["verdict"])
    if Path(info["git"]["repository_root"]).resolve() != root:
        raise ValueError("select the repository root")
    return info["git"]["head"]


def build(root, commit):
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit):
        raise ValueError("invalid commit")
    raw = git(root, "show", commit + ":" + STATE)
    state = read_json(raw)
    validate(state)
    gates = {g["id"]: g for g in state["gates"]}
    refs = {STATE, *(ref for gate in gates.values() for ref in gate["evidence_refs"])}
    refs.update(p for p in state["production"].values() if p)
    manifest = state["design"]["manifest_path"]
    if manifest:
        refs.add(manifest)
    blobs = {}
    for name in sorted(refs):
        entry = git(root, "--literal-pathspecs", "ls-tree", "-z", commit, "--", name)
        if not entry.startswith((b"100644 blob ", b"100755 blob ")):
            raise ValueError("expected committed file: " + name)
        data = git(root, "show", commit + ":" + name)
        if not data:
            raise ValueError("empty checkpoint input: " + name)
        blobs[name] = hashlib.sha256(data).hexdigest()
    if manifest and blobs[manifest] != state["design"]["manifest_sha256"]:
        raise ValueError("design manifest mismatch")
    pending = [g for g in GATES if gates[g]["status"] not in ("pass", "not_applicable")]
    return dict(format="gamedev-checkpoint/1", project=state["project"]["id"], commit=commit,
                stage=state["current_stage"], work=state["work"], inputs=blobs,
                next_gate=pending[0] if pending else None,
                blockers={g: gates[g]["blockers"] for g in GATES if gates[g]["blockers"]})


def checkpoint(root, path, action, destination=None):
    root = root.resolve(strict=True)
    head = clean_head(root)
    if action == "save":
        if path.resolve().is_relative_to(root):
            raise ValueError("save checkpoint outside the repository")
        record = build(root, head)
        for name in record["inputs"]:
            file_at(root, name)
        if clean_head(root) != head:
            raise ValueError("checkout changed while saving")
        with path.open("x", encoding="utf-8") as stream:
            json.dump(record, stream, indent=2)
        return record
    record = read_json(path.read_bytes())
    if record != build(root, record["commit"]):
        raise ValueError("checkpoint does not match committed data")
    if action == "verify":
        if head != record["commit"]:
            raise ValueError("HEAD moved, use a separate worktree to revisit the checkpoint")
        for name in record["inputs"]:
            file_at(root, name)
    elif action == "reopen":
        target = destination.resolve()
        if target.exists() or target.is_relative_to(root) or destination.is_symlink():
            raise ValueError("use a new path outside the source checkout")
        if clean_head(root) != head:
            raise ValueError("source changed before worktree creation")
        git(root, "worktree", "add", "--detach", str(target), record["commit"])
        if clean_head(target) != record["commit"]:
            raise ValueError("inspect new worktree before proceeding")
    else:
        raise ValueError("unknown action")
    return record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["save", "verify", "reopen"])
    parser.add_argument("root", type=Path)
    parser.add_argument("path", type=Path)
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args()
    if args.action == "reopen" and not args.destination:
        parser.error("reopen needs --destination")
    try:
        print(json.dumps(checkpoint(**vars(args))))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        parser.exit(2, str(exc) + "\n")
