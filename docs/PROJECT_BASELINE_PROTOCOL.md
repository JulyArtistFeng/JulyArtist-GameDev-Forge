# Project baseline and worktree safety protocol

## Purpose

Before an existing project is changed, establish the exact local Git baseline, detect uncommitted work and in-progress Git operations, inventory existing worktrees, and decide whether an isolated task worktree can be created. This is a read-only preflight. It does not execute the game engine or change Git state.

## Required preflight

Run from the installed GameDev-Forge package:

```sh
python scripts/audit_project_baseline.py <project-root>
```

Exit zero means the report was generated. Before creating a worktree, the caller must check that `safety.verdict` equals `SAFE_TO_CREATE_WORKTREE`. A blocked verdict still exits zero.

The command prints a `gamedev-project-baseline/1` JSON report. Save it as project evidence only when the project owner has authorized writing to that evidence location. The script itself never writes a report file.

The report records:
- selected project root and conservative engine-marker result;
- Git repository root, exact HEAD, branch, upstream and default-branch hint;
- staged, unstaged, untracked and conflicted paths (names/status only; no file contents);
- merge, rebase, cherry-pick, revert, bisect and sequencer operation markers;
- registered worktrees and their branch/HEAD identities;
- root instruction files, CI workflows, test entrypoints, manifests and common asset roots;
- a mutation-safety verdict and explicit reasons.

## Mutation policy

- `SAFE_TO_CREATE_WORKTREE` means only that the current repository has a clean committed baseline, no detected Git operation, no unresolved conflict and a readable worktree inventory. It is not permission to edit the original worktree.
- Check that the destination path does not already exist and the new branch name is unique before creating an isolated task worktree from the exact recorded HEAD.
- Never use `--force` for worktree creation.
- The default branch is never an implementation target. Prefer a new task branch and worktree even when the default branch is clean.
- `BLOCKED_DIRTY_WORKTREE`: preserve staged, unstaged and untracked changes. Do not stash, reset, clean, checkout, switch, rebase, merge or overwrite them. Continue read-only inspection; request a safe snapshot or owner decision before any mutation.
- `BLOCKED_OPERATION_IN_PROGRESS`: do not interrupt or complete the merge/rebase/cherry-pick/revert/bisect operation automatically.
- `BLOCKED_CONFLICTS`: do not resolve conflicts by choosing a side automatically.
- `BLOCKED_NO_GIT` or `BLOCKED_GIT_UNAVAILABLE`: do not claim an exact revision or safe rollback. Establish a versioned copy under owner-approved conditions before editing.
- `can_edit_in_place` is always false. This audit is not an edit authorization.

## Remote work and pull requests

The local audit cannot see remote pull requests, CI checks, branch protection or review status. When a GitHub/remote connector is available, separately inspect:
- default branch and exact base SHA;
- open PRs touching the target project or same files;
- head SHA, base SHA, mergeability, latest exact-head CI and review status;
- existing remote task branches and recent commits.

Do not infer that an open PR is part of the local checkout. Do not merge or close a PR as a side effect of project intake.

## Engine and evidence boundary

The project marker probe identifies engine markers only. A Godot feature string is not an exact editor version. After project instructions and pinned versions are read, discover the installed binary and verify its exact version before running import, startup, tests or export.

This protocol does not install engines, dependencies or plugins; it does not run import/build/export; it does not authenticate source assets; and it does not prove visual, audio, device or human-playtest quality.

## Stop conditions

Stop mutation when the baseline is dirty, a Git operation is in progress, conflicts exist, the worktree inventory fails, the project root is ambiguous, or required authorization is absent. Continue safe read-only discovery and report the blocker precisely.
