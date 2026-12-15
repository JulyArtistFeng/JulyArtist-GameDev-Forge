---
name: debugging
description: "Diagnoses and repairs a reproducible game defect, then validates the patch against the original failure and adversarial neighboring cases. Use for crashes, incorrect state, duplicated/missing rewards, persistence bugs, timing defects or regressions. Not for speculative cleanup without a symptom."
---

# Debugging and repair validation

## Required inputs

- Reproduction steps, expected and actual result, affected build/commit, logs or trace.
- Relevant code diff and known healthy tests.
- Deterministic seed/input tape where the defect permits it.

## Procedure

1. Reproduce before diagnosing. Record environment, build, starting state, inputs and exact wrong observable. If it does not reproduce, improve the repro or mark the cause unknown.
2. Find the earliest divergence from the expected state/event sequence. Use logs, per-event traces or a minimal subsystem harness. Do not confuse the last visible symptom with the first cause.
3. State the invariant the code violates. Trace the producer, owner, consumers and lifecycle of the affected state.
4. Propose the smallest root-cause repair. Do not add a UI guard or clamp that hides an invalid underlying state unless that is the approved design.
5. Run fail-to-pass: the original repro should fail before the patch and pass after it. If the pre-patch repro does not fail, the test is not proving the reported defect.
6. Run relevant pass-to-pass cases, then adversarial variants for timing, identity, ordering, persistence, pooling, duplicate events, seed and lifecycle as applicable.
7. Add a regression test that would have caught the original defect. Re-run after any later code or data change that can reach the same path.
8. Report root cause only to the level supported by evidence. Separate confirmed cause from plausible contributors.

## Output

Repro case, first divergent event/state, violated invariant, root cause, patch summary, pre/post results, neighboring cases, regression test, residual risk and rollback.
