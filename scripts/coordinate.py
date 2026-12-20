"""Offline, scoped work orders for trusted processes on a clean Git snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

if __package__:
    from .audit_project_baseline import audit
else:
    from audit_project_baseline import audit


def require(ok, why):
    if not ok:
        raise ValueError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dump(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), "duplicate key")
    return dict(pairs)


def names(items):
    require(type(items) is list and items, "empty scope")
    for item in items:
        require(type(item) is str and all(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", part)
                and not part.endswith(".") and not re.fullmatch(r"(?i:con|aux|prn|nul|com\d|lpt\d)", part.split(".")[0])
                for part in item.split("/")), "unsafe path")
    require(len(set(items)) == len(items), "duplicate path")
    return set(items)


def baseline(root):
    report = audit(root)
    require(report["safety"]["can_create_worktree"] and
            Path(report["git"]["repository_root"]) == root, "clean repository root required")
    return report["git"]["head"]


def plan(root, spec):
    require(set(spec) == {"base", "workers"} and baseline(root) == spec["base"], "baseline moved")
    workers = spec["workers"]
    require(type(workers) is dict and workers, "missing workers")
    inputs, owners = set(), {}
    for role, scope in workers.items():
        require(re.fullmatch("[a-z][a-z0-9_-]{0,31}", role) and names([role]), "invalid role")
        require(set(scope) == {"read", "write"}, "missing read or write")
        inputs.update(names(scope["read"]))
        for name in names(scope["write"]):
            require(name not in owners, "multiple writers: " + name)
            owners[name] = role
    paths = inputs | set(owners)
    folded = {}
    for name in paths:
        parts = name.split("/")
        for i in range(1, len(parts)+1):
            prefix = "/".join(parts[:i])
            require(folded.setdefault(prefix.lower(), prefix) == prefix, "case collision")
            require(i == len(parts) or prefix not in paths, "file/directory collision")

    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], timeout=30)

    files = {}
    for name in sorted(paths):
        entry = git("ls-tree", "-z", spec["base"], "--", name)
        if not entry:
            require(name not in inputs, "missing input " + name)
            continue
        require(entry.startswith((b"100644 blob ", b"100755 blob ")) and
                entry.split(b"\t", 1)[1] == name.encode()+b"\0", "not a regular blob")
        files[name] = git("cat-file", "blob", entry.split(b"\t")[0].split()[-1].decode())
    return files, owners


def write_tree(folder, files):
    folder.mkdir()
    for name, data in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(data)


def directory(path):
    require(path.is_dir() and not path.is_symlink() and
            not getattr(path, "is_junction", lambda: False)(), "unsafe folder")


def read_tree(folder, expected):
    result = {}
    parents = {p.as_posix() for s in expected for p in Path(s).parents}
    def visit(base):
        directory(base)
        for path in base.iterdir():
            name = path.relative_to(folder).as_posix()
            if path.is_dir():
                require(name in parents, "unexpected directory " + name)
                visit(path)
            else:
                require(name in expected and not path.is_symlink() and path.is_file()
                        and path.stat().st_nlink == 1, "unexpected file " + name)
                result[name] = path.read_bytes()
    visit(folder)
    require(set(result) == expected, "missing deliverable")
    return result


def coordinate(action, root, spec, run):
    root = root.resolve()
    run = run.absolute()
    require(not run.resolve().is_relative_to(root), "run outside repository")
    files, owners = plan(root, spec)
    ticket = digest(dump(spec))
    if action == "prepare":
        run.mkdir()
        (run / "order.json").write_bytes(dump(spec))
        (run / "workers").mkdir()
    directory(run)
    directory(run / "workers")
    require((run / "order.json").read_bytes() == dump(spec), "order changed")
    candidate = dict(files)
    for role, scope in spec["workers"].items():
        workspace = run / "workers" / role
        owned = set(scope["write"])
        visible = set(scope["read"]) | (owned & files.keys())
        if action == "prepare":
            write_tree(workspace, {k: files[k] for k in visible})
            continue
        received = read_tree(workspace, visible | owned)
        for name, data in received.items():
            if name in owned:
                require(data and data != files.get(name), "empty or unchanged output " + name)
                candidate[name] = data
            else:
                require(files[name] == data, "read-only input modified " + name)
    require(baseline(root) == spec["base"], "baseline moved")
    if action == "prepare":
        return dict(order=ticket, status="ready")
    manifest = {k: digest(v) for k, v in candidate.items()}
    receipt = dict(order=ticket, base=spec["base"], owners=owners, files=manifest,
                   candidate=digest(dump(manifest)), review="not_assessed", status="awaiting_review")
    review = run / "review"
    if action == "collect":
        write_tree(review, candidate)
        with (run / "receipt.json").open("xb") as out:
            out.write(dump(receipt))
    require(read_tree(review, set(candidate)) == candidate, "review copy changed")
    require((run / "receipt.json").read_bytes() == dump(receipt), "receipt changed")
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "collect", "verify"])
    for arg in ["root", "order", "run"]:
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    try:
        spec = json.loads(args.order.read_bytes(), object_pairs_hook=unique)
        print(json.dumps(coordinate(args.action, args.root, spec, args.run), indent=2))
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
        sys.exit("Blocked: " + str(exc))
