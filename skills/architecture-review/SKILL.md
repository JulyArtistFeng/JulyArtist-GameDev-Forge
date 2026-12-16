---
name: architecture-review
description: "Performs a read-only review of game-project architecture, state ownership, dependencies, save boundaries and change impact. Use for architecture proposals, major features or structural risk. Not for implementing features, fixing a reproduced bug or replacing approved design."
---

# Architecture Review

## Purpose
Find the smallest architecture that safely supports approved behavior and the current project. Review first; do not refactor as part of the review.

## Required inputs
- Exact repository revision and project instructions.
- Approved requirement IDs and proposed change/concern.
- Relevant source, scene/resource graph, data model, tests and save format.

## Procedure
1. Establish exact revision; inspect callers, state owners, persistence boundaries and build/test entrypoints.
2. Trace input to state change, feedback, persistence and recovery. Identify duplicated sources of truth and hidden shared state.
3. Map module/scene/resource dependencies and blast radius, including saves, async work, lifecycle and platforms.
4. For consequential choices, sketch two viable shapes: responsibilities, data structures, interfaces, state ownership and migration cost. Choose the least complex shape satisfying approved requirements.
5. Check invalid states, retries, repeated commands, interrupted saves, scene re-entry and upgrade paths.
6. Separate verified facts, inferences and assumptions. Cite exact files/symbols and concrete paths.
7. Rank findings by severity/likelihood. Include minimal remedy, tradeoff and whether behavior changes.
8. Return a read-only report. Behavioral changes require separate implementation and verification.

## Output
Architecture map, state/data ownership, dependency/blast-radius summary, alternatives, severity-ranked findings and open decisions.

## Boundaries
- Read-only: do not edit code or create migrations.
- Approved behavior outranks implementation convenience.
- Do not report style preference as a defect.
