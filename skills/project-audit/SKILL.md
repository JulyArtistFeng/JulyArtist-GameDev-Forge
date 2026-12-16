---
name: project-audit
description: "Inspects an existing game repository before implementation or takeover. Use when the project baseline, engine/version, build path, save format, asset pipeline, test coverage or implementation state is unknown. Read-only by default; not for writing a GDD or implementing a fix."
---

# Project audit

## Purpose

Establish what is actually present and runnable before planning changes. This is a bounded engineering audit, not a whole-project rewrite or design review.

## Required inputs

- Target repository/path and requested scope.
- Any approved JulyArtist-GDD-Forge handoff or user-approved specification.
- Available shell, engine, build and test tools.

## Procedure

1. Run `python scripts/audit_project_baseline.py <project-root>` before implementation. Read repository-level instructions (`AGENTS.md`, `README`, build docs, contribution rules) and corroborate the report with `git status`, branch and exact current commit. The report is read-only and does not see remote PRs. Preserve user changes; do not reset, clean, stash, checkout or overwrite.
2. If available, run the read-only `python scripts/probe_project.py <project-root>` marker probe. Corroborate its result with project metadata, manifests and lockfiles; it does not execute the engine or prove the exact installed version. Record confidence and conflicts. Do not infer from user history or from an unrelated repository.
3. Find the actual launch, test, import, export and packaging entrypoints. Check whether required tools are installed before invoking them.
4. Inventory only scope-relevant systems: code owners, data sources, generated assets, save schema/migrations, tests, CI, runtime logs and build artifacts.
5. Read the approved design handoff. Map its stable unit IDs to code/data/test locations. Mark each as absent, partial, implemented-but-unverified, verified, blocked or ambiguous.
6. Identify the smallest high-risk player journey and the first command that could safely establish a baseline. Do not modify production code during this audit.
7. Produce a concise audit: exact baseline, branch/upstream, dirty/staged/unstaged/untracked state, active Git operations, existing worktrees, remote PR/CI state when available, detected stack, available tools, relevant files, handoff coverage, known defects, unknowns, risks, and the next smallest task.
8. If the report verdict is `SAFE_TO_CREATE_WORKTREE`, check destination and branch uniqueness and create a separate task worktree from the exact HEAD. The report never authorizes in-place edits. If dirty or an operation/conflict is detected, stop mutation and continue read-only work.

## Output and verdicts

Use `FOUND`, `ABSENT`, `UNKNOWN` and `CONFLICT` for discovery. Use `PASS`, `FAIL`, `BLOCKED` and `NOT ASSESSED` only for checks actually performed. An empty test directory does not mean tests passed.

## Stop conditions

Stop before edits if the target repository is ambiguous, user changes would be overwritten, a required design decision is missing, or the requested action exceeds authorization. Continue unrelated read-only discovery when safe.
