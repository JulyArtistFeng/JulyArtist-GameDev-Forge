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

## Release readiness

- All required tasks and design handoff units have an explicit status.
- No required unit is silently dropped or reclassified as not applicable.
- Tests and builds refer to the same identified revision where claimed.
- Save migration, rollback, packaging and platform requirements are tested when in scope.
- Performance is measured against the agreed target device and budgets.
- External publishing remains blocked without authorization.
- Any unverified requirement remains visible as a gap.

## Comparative evaluation

Evaluate JulyArtist-GameDev-Forge against direct single-agent execution on the same task, project baseline, model/tool permissions and time limit. Measure task completion, regressions, root-cause accuracy, evidence quality, rework, integration conflicts and player-journey outcome. Do not claim superiority from documentation completeness or agent count.
