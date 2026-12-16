---
name: task-planning
description: "Turns approved game requirements and a verified project baseline into small implementation tasks with dependencies, acceptance tests and rollback. Use before a multi-step code change or milestone. Not for creating or rewriting a GDD, narrative, mechanics or product scope."
---

# Implementation task planning

## Purpose

Create an executable plan from approved design without taking ownership of design decisions.

## Required inputs

- Project audit or equivalent verified baseline.
- Approved requirement IDs and handoff revision (`gdd-handoff/1` when supplied).
- Target platform/engine decisions and constraints, including any explicitly undecided fields.

## Procedure

Read the complete applicable design and amendments before planning visual work. Generate and inspect the missing [target views](../../docs/VISUAL_TARGETS.md) first. Record sparse and peak states, data limits, image IDs, composition and input tolerances on the task.

1. Select one player-visible or engineering outcome that matters now. Do not plan the entire game if only the next milestone is authorized.
2. Map the outcome to source handoff unit IDs and acceptance criteria. Preserve the exact design wording and stable identifiers.
3. Split work into tasks that each change one coherent behavior or dependency. Each task must name objective, scope, excluded scope, dependencies, likely files/systems, risk, rollback point and owner.
4. Define a distinguishing acceptance check for every task. Prefer observable input → state change → feedback → persistence/recovery. Include negative cases and repeated actions where relevant.
5. Build a dependency graph. Identify the critical path and independent work. Do not create artificial parallelism or agent tasks before the host and file ownership support them.
6. Mark decisions as approved, proposed or undecided. Never silently lock an engine, platform, package, API or behavior because it seems convenient.
7. Return the next executable task first, then the remaining tasks for the current milestone. Avoid speculative task backlogs.

## Escalation

If acceptance depends on changing player intent, mechanics, narrative, progression, content scope or other design canon, record a design question and route it back to the user/JulyArtist-GDD-Forge. Continue only independent implementation work.

## Output

Create `gamedev-dev-task/1` records or the project's existing issue/task format. Do not create a duplicate task system when the repository already has one.
