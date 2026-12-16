---
name: implementation
description: "Implements one bounded game-development task against an existing project and approved design. Use for coding, data changes, engine integration or a scoped feature. Not for redesigning the game, migrating engines, broad refactors or claiming unrun verification."
---

# Implementation

## Required inputs

- Exact project baseline and working-tree status.
- One approved task with acceptance criteria, scope and rollback point.
- Relevant project instructions, code conventions, dependencies and test entrypoints.

## Procedure

Before feature coding, open [visual targets](../../docs/VISUAL_TARGETS.md) for the matching revision. Generate and review missing views for visual work. Reuse current approved ones. Separate mutable controls and data from painted backgrounds. Use real population limits, typography, icon bounds and projected scale.

1. Read the relevant source and tests before editing. Trace the real data/state path and identify the owning source of truth.
2. Reproduce current behavior or add a failing test where practical. Record the initial state and the smallest observable symptom.
3. Implement the smallest root-cause change. Preserve stable IDs, save compatibility, existing architecture and user changes. Avoid unrelated formatting or refactoring.
4. Keep engine/API calls aligned with the detected project version. Verify dependencies before adding them. Do not change engine, language, platform or build system without approval.
5. Update tests and affected data/contracts. Consider failure, retry, duplicate input, reload, scene re-entry and lifecycle edges when relevant.
6. Inspect the diff for accidental changes, new dependencies, secrets, generated files, licensing issues and scope drift.
7. Run the relevant checks. If verification is assigned to another Skill, leave a precise handoff rather than claiming completion.

## Required report

Changed files, behavior changed, design unit/task IDs, commands actually run, test outcomes, migration or compatibility implications, unresolved risks, rollback path and the exact next verification step.

## Hard boundaries

Do not invent a design decision to make code easier. Do not replace a production asset with a disposable placeholder while claiming a player-ready result. Do not overwrite saves or user data. Do not commit, push, publish or deploy unless authorized.
