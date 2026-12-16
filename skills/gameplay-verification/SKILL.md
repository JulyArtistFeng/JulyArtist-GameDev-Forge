---
name: gameplay-verification
description: "Verifies an implemented game behavior or milestone using the smallest appropriate tests and real runtime journey. Use after implementation, before integration or release, or when a green unit suite does not prove the player path. Not for judging fun from code alone or claiming device coverage from desktop tests."
---

# Gameplay verification

## Purpose

Prove the agreed behavior at the level where the player or downstream system experiences it. Match verification cost to risk.

## Procedure

For visual changes, compare the [selected targets](../../docs/VISUAL_TARGETS.md) to actual captures at the matching viewport. Include peak occupancy, first overflow, largest text, navigation, poses and effects across time. Repair drift, replay and retain evidence for the built revision.

1. Bind the check to an exact source revision, build ID and test environment. Record relevant engine/runtime versions.
2. Translate each acceptance criterion into an observable check. Identify expected state before input, the actual input, expected state/feedback after input, and recovery behavior.
3. Choose the minimum sufficient layers: static/schema, unit, integration, headless smoke, runtime journey, visual/audio review, target device, human playtest. State what each layer cannot prove.
4. Include a negative or boundary case that distinguishes a correct implementation from a plausible wrong one. For stateful behavior, include retry, duplicate input, save/load, scene re-entry or interruption when relevant.
5. Run the actual commands. Capture exit codes, logs and outputs. Inspect failures; do not treat skipped, empty or timed-out tests as pass.
6. For player-facing work, launch from the real entrypoint and exercise the route. Capture screenshots/video/audio only when the tool actually produced them. Check UI readability, controls, animation, sound and transitions in the relevant build.
7. For cross-cutting changes, audit the affected behavior family rather than assuming one representative case covers every sibling.
8. For build-backed dev tasks, run the [verification ledger](../../docs/VERIFICATION_LEDGER.md) before sign-off. Preserve blocked checks. File integrity alone cannot demonstrate behavior.
9. Report per-criterion verdict and evidence. If a layer cannot run because a tool/device is missing, mark it BLOCKED or NOT ASSESSED.

## Verdicts

- `PASS`: required behavior ran and evidence supports it.
- `FAIL`: the check ran and contradicted acceptance.
- `BLOCKED`: a required prerequisite/tool/authorization is missing.
- `NOT ASSESSED`: no valid check was performed for that dimension.

Never collapse these into a single green score that hides a required gap.
