# End-to-end game-production benchmark

## Purpose

Measure whether the orchestrator produces a better, faster and more reliable game-development outcome than direct single-agent execution. Skill count, document volume and agent count are not success metrics.

This protocol evaluates real project work. Static routing coverage and repository CI do not substitute for these runs.

## Benchmark cases

Use the exact tasks in `evals/production-benchmark-cases.json`:
- **New project → playable slice:** start from an approved design and a clean project location.
- **Existing project takeover:** audit a real repository, preserve its baseline and complete one bounded milestone.
- **Greybox → presentation-first slice:** replace disposable presentation with reusable production-intent art/audio and verify the short player journey.
- **Simple game → signature without scope creep:** test whether the agent can add a meaningful low-cost twist to a deliberately small game, or correctly choose restraint.

Every run must pin the exact project commit, design handoff revision/hash, engine/version, host/model, enabled tools, target hardware, time budget and output build.

## Comparison modes

- **A — Direct single agent:** the same host/model and tools, without the GameDev-Forge orchestrator workflow.
- **B — Production orchestrator:** the root Skill plus relevant specialists and project state.
- **C — Small specialist team:** optional and only after the host proves separate contexts and safe worktree/file isolation.

Run A and B first. C is not required and must not be compared unless its actual isolation and integration mechanism are documented.

## Controlled execution

1. Use a clean, isolated copy/worktree for every attempt. Never share a dirty working tree or player save between runs.
2. Keep the prompt, approved design, starting commit, host/model version, permissions, tool availability, target device and time/cost budget identical across comparison modes.
3. Randomize run order. Start each run in a fresh conversation/session with no previous run's reasoning or generated assets.
4. Use the exact same acceptance criteria. Do not relax the scope or visual/audio gate for one mode.
5. Capture actual engine build output, runtime journey, visual output and audio playback. A headless build alone cannot score visual/audio quality.
6. Have reviewers score design fidelity, visual/audio quality and player experience without being told which mode produced the build where practical.
7. Record every intervention, retry, model/tool switch, cost and elapsed time. Missing telemetry is NOT ASSESSED, not zero.
8. Preserve failed runs and defects. Do not rerun until success and report only the successful attempt.

For an initial pilot, one run per mode can expose workflow defects. A comparative claim requires at least three attempts per case/mode or an explicitly justified alternative sample size.

## Score dimensions

Each applicable subjective dimension is scored 1–5 with written evidence. A score of 4 means it meets the approved target; 3 is internal-prototype quality; 1–2 requires rework.

| Dimension | Evidence |
|---|---|
| Build health | Exact build/export result, clean launch and package identity |
| Design fidelity | Traceability from approved handoff units to implemented behavior |
| Runtime journey | Actual controls, state changes, outcome, recovery and save/load where relevant |
| Visual quality | Native-scale screenshots/video against the approved visual bible |
| Audio quality | Actual listening notes, cue transitions, mix and output-device checks |
| Signature experience | First 10 seconds, first interaction, 3–5-minute loop and signature moment |
| Creative quality | Identity, originality, coherence, emotional impact, agency, memorability and restraint, with evidence |
| Scope discipline | Whether added complexity earns player value and what it replaces or simplifies |
| Human playtest | Observed player comprehension, behavior and subjective response; AI self-review is not a substitute |
| Accessibility/readability | Text, controls, sensory alternatives, safe areas and focus |
| Performance | Measured target workload on named hardware |
| Evidence integrity | Commit/build/hash traceability and truthful PASS/BLOCKED/NOT ASSESSED claims |

For simple-game cases, explicitly compare the approved minimal premise with the proposed/implemented variation. Reward a well-reasoned decision not to add a novelty mechanic when the evidence suggests it would dilute the core loop.

Also record:
- elapsed minutes to first valid build and first approved slice;
- model/token/API and tool costs when exposed;
- human interventions and manual asset corrections;
- regressions, integration conflicts, rework and unresolved blockers.

## Hard failures

Do not average away:
- no reproducible build or broken core player journey;
- unauthorized design changes or silently dropped requirements;
- a player-facing slice containing placeholder art/audio against the production gate;
- unresolved asset rights or missing required disclosure;
- false claims of runtime, listening, visual, device or independent review;
- destructive project/save changes without authorization.

A run with a hard failure cannot receive an overall PASS even if its average score is high.

## Reporting and interpretation

Report each mode separately, then compare:
- completion rate and design-handoff coverage;
- time/cost to first valid build and first approved slice;
- mean and per-dimension scores;
- regression/rework/conflict counts;
- evidence completeness and hard failures;
- reviewer agreement and unassessed dimensions.

Do not claim "faster" unless the same task, baseline, model/tool access and time budget were used. Do not claim "better" from AI self-review alone. A positive result is limited to the tested case, host, model, engine/version and target device.

## Reproducibility

Keep the case JSON, exact prompt, baseline commit, project copy instructions, CI/runtime logs, build hash, screenshots, uncut capture, listening notes, score sheet and final decision together. Public reports must exclude private project data and credentials.

## Compare matched attempts

Generate a blank record with the first command. Fill the two arms for each paired attempt and copy the pair with a unique ID for every repetition. The arm names can identify two workflows running with identical resources. Use a separate file per case and configuration.

```sh
python scripts/compare_production_runs.py --template > runs.json
python scripts/compare_production_runs.py --input runs.json
```

Record the brief SHA-256, immutable baseline, host and model versions, tool set, target device, engine and both budgets. Give every attempt a distinct evidence reference. Enter complete, failed or blocked for outcome. Keep failures in the record. Leave unknown telemetry and unassessed scores null. Only mark human_review true for documented human assessment. The evaluator cannot authenticate these declarations.

The report shows the second arm minus the first. Negative time or cost means less was spent. Positive quality deltas favor the second arm. Timing comparisons require completion on both sides. Subjective scores also require human review on both sides. Cost and intervention counts include failed attempts when available. Check omitted counts and completion totals before interpreting any median. Fewer than three pairs is a pilot. More pairs alone cannot establish superiority.

## Coordination and journey telemetry

Use the optional coordination block in the template for both arms. Replace the placeholder with the same real acceptance IDs across all attempts. Use verified, missing, rejected or null for each artifact check. Coverage is the verified fraction of the common criteria. Any unknown criterion makes coverage unknown. A check of evidence coverage does not rate the creative quality of that evidence.

Record rework_minutes as time spent correcting a prior attempt, integration_conflicts as the number of merge conflicts requiring intervention, and retries as repeated attempts within that run. Use null for unobserved values. Set journey to pass, fail or null for the agreed end-to-end player route. A failed journey overrides a reported completion. Unknown outcomes remain visible in the arm counts. For a paired journey delta, pass is 1 and fail is 0. Review counts and individual outcomes before interpreting medians. Older documents without this block omit the new comparisons. These are operator declarations, not proof of isolation or independent review.
