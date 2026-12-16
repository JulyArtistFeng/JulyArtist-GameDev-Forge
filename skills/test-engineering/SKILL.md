---
name: test-engineering
description: "Designs focused tests for game rules, state machines, saves, invariants and regressions. Use for test strategy or meaningful automated coverage. Not for claiming a human playtest, judging fun or running a device review."
---

# Test Engineering

## Purpose
Create tests that fail when player-visible or system behavior is wrong, not tests that mirror implementation details.

## Required inputs
- Approved requirement IDs and observable expected behavior.
- Exact project baseline, existing test framework and runnable commands.
- Reproducible example, invariant or boundary to protect.

## Procedure
1. Define starting state, action/event, expected state, feedback, persistence and recovery.
2. Choose the narrowest useful existing layer: unit, component, integration, simulation, property, runtime or regression. Do not add a framework before inspecting the project.
3. For a clear, cheap defect, write a failing test first and run it before the fix. Confirm the intended failure. If impractical, record why and use the closest useful check.
4. Translate design promises into invariants and state-transition checks. Include negative, boundary, duplicate, retry, interruption, save/load and scene re-entry cases where relevant.
5. Test behavior, not private implementation. Avoid brittle mocks and unrelated fixture churn.
6. Validate the test runner itself. Where practical, introduce a controlled failure/mutant and confirm non-zero failure; restore and verify clean state.
7. Use semantic mutation only when a meaningful behavior mutation exists. A mutation is killed only when tests fail for the expected reason.
8. Run exact tests and inspect logs/reports/exit codes. Zero exit is insufficient if script errors were swallowed or no assertions ran.
9. Bind results to revision, framework/version, command, environment and fixture hashes.
10. Hand player journeys to gameplay-verification. Automated tests do not prove fun or comprehension.

## Output
Focused test plan/harness, failing-before/passing-after evidence where practical, invariants, boundary coverage, runner self-check and untested behavior.

## Boundaries
- Prefer no test over a brittle or misleading test.
- Do not weaken correct assertions to make a build green.
- Test counts are not proof of fun or full correctness.
