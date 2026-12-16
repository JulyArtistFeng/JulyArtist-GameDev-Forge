# Definition of done for JulyArtist-GameDev-Forge

## Skill-level contract

Every Skill must declare:

- a precise positive trigger and explicit non-triggers;
- required inputs and how to report missing inputs;
- the smallest complete procedure;
- expected output artifacts and stable identifiers;
- acceptance criteria and the evidence required to claim PASS;
- recovery/rollback and escalation paths;
- tool and engine assumptions, with an explicit no-tool fallback where meaningful;
- at least one positive and one negative routing scenario.

## Project continuity contract

A multi-session project maintains a valid `gamedev-project-state/1` record. It pins the repository baseline, approved design revision/hash, detected engine/version, target platforms, current stage, all required gate states, production bible/manifest references, task IDs and evidence locations. A gate cannot be marked PASS without evidence and an approver; content-scale PASS requires the art/audio bibles, golden samples, playable slice and pipeline lock to pass or be explicitly approved not applicable. Shared learning is proposal-only and never silently rewrites Skills.

## Signature-experience contract

A player-facing vertical slice is reviewed for the first 10 seconds, first meaningful interaction, first 3–5-minute core loop and one approved signature moment. Critical visual/audio, readability and performance dimensions require evidence on the named build/target. AI self-review does not substitute for human playtest or final commercial sign-off.

## Execution-level contract

A task report must bind to the exact project revision and distinguish planned, implemented, verified, blocked and not assessed. It must include actual commands, results, relevant output paths, evidence hashes where available, changed files, unresolved deviations and the next action.

## Verification matrix

| Layer | What it can prove | What it cannot prove alone |
|---|---|---|
| Static/schema checks | Structure, IDs, references, formatting, declared constraints | Runtime behavior or design quality |
| Unit tests | Isolated rule/function behavior under tested cases | Full system integration or fun |
| Integration tests | Connected subsystem behavior under controlled conditions | Real-device performance or human comprehension |
| Headless smoke | Startup and selected runtime errors in the headless environment | Rendering, audio, input feel, device behavior |
| Runtime journey | Actual path through the running build | Broad user appeal or untested platforms |
| Visual/audio review | Readability, timing, sound, motion and presentation in observed captures | Hidden state correctness or long-term stability |
| Device/build test | Install, launch, lifecycle and performance on named hardware/build | Other devices or store acceptance |
| Human playtest | Observed player comprehension, behavior and subjective response | Exhaustive correctness |

## Presentation and content readiness

For a commercial-intent game with visual/audio presentation, content expansion and player-facing demo readiness require the gates in `docs/ART_AUDIO_FIRST_PRODUCTION.md` and `docs/PLAYER_READY_DEMO_GATE.md`: approved production bibles, accepted golden samples, a playable slice reviewed in-game and by actual listening, reusable pipelines, rights clearance and human sign-off. A generated asset, manifest PASS or CI PASS alone is insufficient.

## Release readiness

- All required tasks and design handoff units have an explicit status.
- No required unit is silently dropped or reclassified as not applicable.
- Tests and builds refer to the same identified revision where claimed.
- Save migration, rollback, packaging and platform requirements are tested when in scope.
- Performance is measured against the agreed target device and budgets.
- Visual and audio production quality has been reviewed on the declared target build; unresolved or unassessed dimensions remain explicit.
- External publishing remains blocked without authorization.
- Any unverified requirement remains visible as a gap.

## Comparative evaluation

Evaluate JulyArtist-GameDev-Forge against direct single-agent execution on the same task, project baseline, model/tool permissions and time limit. Measure task completion, regressions, root-cause accuracy, evidence quality, rework, integration conflicts and player-journey outcome. Do not claim superiority from documentation completeness or agent count.
