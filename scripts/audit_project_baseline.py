#!/usr/bin/env python3
"""Read-only project baseline and Git worktree-safety audit."""
import argparse
from datetime import datetime, timezone
import json
import subprocess
from pathlib import Path

if __package__:
    from .probe_project import probe
else:
    from probe_project import probe

FORMAT = "gamedev-project-baseline/1"
INSTRUCTIONS = (
    "AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md",
    "CONTRIBUTING.md", ".github/CONTRIBUTING.md",
)
TEST_ENTRYPOINTS = (
    "tests", "test", "verify.py", "tools/verify.py", "tools/test.py",
    "pytest.ini", "pyproject.toml", "Makefile",
)
MANIFEST_FILES = (
    "project.godot", "export_presets.cfg", "ProjectSettings/ProjectVersion.txt",
    "package.json", "pyproject.toml", "Cargo.toml", "go.mod",
    "requirements.txt", "Pipfile", "composer.json",
)
ASSET_ROOTS = ("assets", "art", "audio", "data", "src", "content")
GIT_OPERATIONS = (
    ("merge", "MERGE_HEAD"),
    ("cherry_pick", "CHERRY_PICK_HEAD"),
    ("revert", "REVERT_HEAD"),
    ("bisect", "BISECT_LOG"),
    ("rebase_apply", "rebase-apply"),
    ("rebase_merge", "rebase-merge"),
    ("sequencer", "sequencer"),
)


def _run_git(root, args, timeout=15):
    return subprocess.run(
        ["git", "--no-optional-locks", "-C", str(root), *args],
        cwd=str(root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )


def _worktrees(output):
    result = []
    current = None

    def finish():
        if current is not None:
            result.append({
                "path": current.get("path"),
                "head": current.get("head"),
                "branch": current.get("branch"),
                "detached": current.get("detached", False),
                "bare": current.get("bare", False),
            })

    for line in output.splitlines():
        if not line:
            finish()
            current = None
            continue
        if line.startswith("worktree "):
            finish()
            current = {"path": line[len("worktree "):]}
        elif current is not None and line.startswith("HEAD "):
            current["head"] = line[len("HEAD "):]
        elif current is not None and line.startswith("branch "):
            current["branch"] = line[len("branch "):].removeprefix("refs/heads/")
        elif current is not None and line == "detached":
            current["detached"] = True
        elif current is not None and line == "bare":
            current["bare"] = True
    finish()
    return result


def _changes(output):
    changes = []
    for line in output.splitlines():
        if not line or line.startswith("#"):
            continue
        if line.startswith("? "):
            changes.append({
                "path": line[2:], "kind": "untracked",
                "staged": False, "unstaged": False,
                "untracked": True, "conflict": False,
            })
            continue
        kind = line[0]
        if kind not in {"1", "2", "u"}:
            continue
        limit = {"1": 8, "2": 9, "u": 10}[kind]
        fields = line.split(" ", limit)
        if len(fields) <= limit:
            continue
        xy = fields[1]
        path = fields[limit]
        if kind == "2":
            path = path.split("\t", 1)[0]
        conflict = kind == "u" or "U" in xy or xy in {"AA", "DD"}
        changes.append({
            "path": path,
            "kind": {"1": "ordinary", "2": "renamed", "u": "unmerged"}[kind],
            "staged": xy[0] != ".",
            "unstaged": xy[1] != ".",
            "untracked": False,
            "conflict": conflict,
        })
    return changes


def _operation_state(repo_root):
    operations = []
    for label, marker in GIT_OPERATIONS:
        result = _run_git(repo_root, ["rev-parse", "--git-path", marker])
        if result.returncode != 0:
            continue
        candidate = Path(result.stdout.strip())
        if not candidate.is_absolute():
            candidate = repo_root / candidate
        if candidate.exists():
            operations.append(label)
    return operations


def _project_files(root):
    instructions = [name for name in INSTRUCTIONS if (root / name).is_file()]
    workflows_dir = root / ".github" / "workflows"
    workflows = sorted(
        str(path.relative_to(root).as_posix())
        for path in workflows_dir.iterdir()
        if path.is_file()
    ) if workflows_dir.is_dir() else []
    tests = [name for name in TEST_ENTRYPOINTS if (root / name).exists()]
    manifests = [name for name in MANIFEST_FILES if (root / name).is_file()]
    manifests.extend(sorted(path.name for path in root.glob("*.uproject") if path.is_file()))
    assets = [name for name in ASSET_ROOTS if (root / name).is_dir()]
    return {
        "instructions": instructions,
        "ci_workflows": workflows,
        "test_entrypoints": tests,
        "manifest_files": sorted(set(manifests)),
        "asset_roots": assets,
    }


def _git_audit(root):
    try:
        top = _run_git(root, ["rev-parse", "--show-toplevel"])
    except FileNotFoundError:
        return {"status": "BLOCKED", "reason": "git executable is not available"}
    except subprocess.TimeoutExpired:
        return {"status": "BLOCKED", "reason": "git preflight timed out"}

    if top.returncode != 0:
        if "not a git repository" in (top.stderr or "").lower():
            return {"status": "ABSENT", "reason": "selected project root is not inside a Git repository"}
        return {"status": "BLOCKED", "reason": (top.stderr or "git root probe failed").strip()}

    repo_root = Path(top.stdout.strip()).resolve()
    try:
        status = _run_git(repo_root, ["status", "--porcelain=v2", "--branch", "--untracked-files=all"])
        head = _run_git(repo_root, ["rev-parse", "HEAD"])
        branch = _run_git(repo_root, ["branch", "--show-current"])
        upstream = _run_git(repo_root, ["rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"])
        worktree_result = _run_git(repo_root, ["worktree", "list", "--porcelain"])
    except FileNotFoundError:
        return {"status": "BLOCKED", "reason": "git executable disappeared during audit"}
    except subprocess.TimeoutExpired:
        return {"status": "BLOCKED", "reason": "git audit command timed out"}

    if any(item.returncode != 0 for item in (status, head, branch, worktree_result)):
        reason = next(
            (item.stderr.strip() for item in (status, head, branch, worktree_result) if item.returncode != 0 and item.stderr.strip()),
            "one or more read-only Git queries failed",
        )
        return {"status": "BLOCKED", "reason": reason}

    changes = _changes(status.stdout)
    operations = _operation_state(repo_root)
    worktrees = _worktrees(worktree_result.stdout)
    branch_name = branch.stdout.strip() or None
    default_ref = _run_git(repo_root, ["symbolic-ref", "refs/remotes/origin/HEAD"])
    default_branch = branch_name in {"main", "master"}
    if branch_name and default_ref.returncode == 0:
        default_branch = default_ref.stdout.strip().removeprefix("refs/remotes/origin/") == branch_name

    staged = sum(1 for item in changes if item["staged"])
    unstaged = sum(1 for item in changes if item["unstaged"])
    untracked = sum(1 for item in changes if item["untracked"])
    conflicts = sum(1 for item in changes if item["conflict"])
    dirty = bool(changes)
    worktrees_ok = worktree_result.returncode == 0
    can_create = not dirty and not operations and conflicts == 0 and worktrees_ok
    reasons = []
    if operations:
        reasons.append("Git operation in progress: " + ", ".join(operations))
    if conflicts:
        reasons.append(str(conflicts) + " unresolved/conflicted path(s) detected")
    if dirty:
        reasons.append(
            "Working tree contains changes (staged=" + str(staged)
            + ", unstaged=" + str(unstaged) + ", untracked=" + str(untracked)
            + "); preserve them and do not stash, reset, clean or overwrite."
        )
    if not worktrees_ok:
        reasons.append("Git worktree inventory could not be verified.")
    if can_create:
        reasons.append("Committed baseline is clean; a separate worktree can be created after checking destination and branch uniqueness.")
    if default_branch:
        reasons.append("Current branch appears to be the default branch; do not implement directly on it.")
    if not reasons:
        reasons.append("Project baseline requires manual review before any mutation.")

    if operations:
        verdict = "BLOCKED_OPERATION_IN_PROGRESS"
        action = "preserve_current_git_operation_and_continue_read_only"
    elif conflicts:
        verdict = "BLOCKED_CONFLICTS"
        action = "resolve_or_review_conflicts_without_automatic_cleanup"
    elif dirty:
        verdict = "BLOCKED_DIRTY_WORKTREE"
        action = "preserve_all_changes_and_request_or_establish_a_safe_snapshot"
    elif not worktrees_ok:
        verdict = "BLOCKED_WORKTREE_INVENTORY"
        action = "repair_git_worktree_visibility_before_editing"
    elif can_create:
        verdict = "SAFE_TO_CREATE_WORKTREE"
        action = "create_a_new_task_worktree_from_the_exact_head"
    else:
        verdict = "BLOCKED"
        action = "continue_read_only_and_review_baseline"

    return {
        "status": "FOUND",
        "repository_root": str(repo_root),
        "head": head.stdout.strip(),
        "branch": branch_name,
        "upstream": upstream.stdout.strip() if upstream.returncode == 0 else None,
        "default_branch": default_branch if branch_name else None,
        "dirty": dirty,
        "counts": {
            "staged": staged,
            "unstaged": unstaged,
            "untracked": untracked,
            "conflicts": conflicts,
        },
        "changes": changes,
        "operations": operations,
        "worktrees_status": "FOUND" if worktrees_ok else "BLOCKED",
        "worktrees": worktrees,
        "safety": {
            "verdict": verdict,
            "can_create_worktree": can_create,
            "can_edit_in_place": False,
            "recommended_action": action,
            "reasons": reasons,
        },
    }


def audit(root, now=None):
    root = Path(root).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError("project root must be an existing directory")

    detected = probe(root)
    git = _git_audit(root)
    if git["status"] != "FOUND":
        safety = {
            "verdict": "BLOCKED_NO_GIT" if git["status"] == "ABSENT" else "BLOCKED_GIT_UNAVAILABLE",
            "can_create_worktree": False,
            "can_edit_in_place": False,
            "recommended_action": "continue_read_only_and_establish_a_versioned_baseline_before_mutation",
            "reasons": [git.get("reason", "Git baseline unavailable")],
        }
    else:
        safety = git.pop("safety")

    stamp = now or datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    return {
        "format": FORMAT,
        "generated_at_utc": stamp,
        "project_root": str(root),
        "project_probe": {
            "status": detected["status"],
            "engine": detected["engine"],
            "version": detected["version"],
            "version_status": detected["version_status"],
            "markers": detected["markers"],
        },
        "git": git,
        "project_files": _project_files(root),
        "safety": safety,
        "mutated_files": False,
        "scope": "read-only filesystem and local Git baseline audit; does not inspect remote pull requests, execute an engine, authenticate assets, or authorize edits",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.project_root), ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, TypeError, subprocess.TimeoutExpired) as error:
        print(json.dumps({"result": "INVALID", "reason": str(error)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
