# Agent operating model

## Goal

Make JulyArtist-GameDev-Forge capable of carrying a complete game-production lifecycle while remaining portable across compatible agent hosts, models, engines and tools. The system must work as one strong agent first and gain a small specialist team only when the host can support genuine isolation.

## Product boundary

- JulyArtist-GDD-Forge owns game design, creative canon, mechanics, narrative, progression, content scope and approved design handoff.
- JulyArtist-GameDev-Forge owns project takeover, production planning, architecture review, implementation, art/audio production workflow, integration, testing, runtime verification, optimization, build and release preparation.
- The orchestrator may propose improvements to design, but only JulyArtist-GDD-Forge/user can approve changes to design canon.

## Operating modes

### Mode A — Single orchestrator (default)

One primary agent owns the whole task. It loads the root Skill, maintains project state, routes to only the necessary specialist Skills, implements sequentially, verifies and reports. This mode is the baseline for quality, cost and completion-time comparisons.

### Mode B — Small specialist team (opt-in by capability)

Enable only when the host confirms:
- subagents have separate context and can receive scoped work orders;
- concurrent edits can be isolated by separate worktrees/branches or an equivalent safe mechanism;
- the coordinator can inspect, integrate and test all outputs;
- the reviewer can be isolated from implementation rationale.

If any condition is missing, use Mode A. Do not simulate parallelism by asking multiple agents to edit the same working tree.

## Roles

| Role | Owns | Must not |
|---|---|---|
| Producer / coordinator | Project state, milestones, task DAG, work orders, gate decisions, integration and final report | Rewrite the GDD, hide blockers or mark unverified work complete |
| Architecture / engineering | Read-only architecture review, bounded implementation, engine integration | Change design canon or take files outside its work order |
| Visual / technical art | Style contract, source art, animation, UI assets, VFX and import evidence | Batch-produce before golden samples or change approved art direction silently |
| Audio | Sonic identity, music, SFX, ambience, routing, mix and listening evidence | Use uncleared media or claim listening that did not happen |
| QA / independent reviewer | Test design, runtime journeys, adversarial review and evidence audit | Modify implementation during independent review |
| Build / release | Reproducible packages, install/launch checks, release notes and platform readiness | Publish, submit or deploy without authorization |

These are responsibilities, not a mandatory fixed roster. One agent may hold multiple roles in Mode A. Create a separate agent only when parallel work is independent and its handoff cost is lower than the expected time saved.

## Project memory and continuity

Every multi-session project should maintain `.gamedev-forge/project.json` using `gamedev-project-state/1`.

The state file records:
- exact repository baseline and approved design handoff revision/hash;
- detected or approved engine/version and target platforms;
- current production stage and gate decisions;
- paths to visual/audio bibles, style contract and media manifests;
- active, blocked and completed task IDs;
- decision, evidence and project-lesson log locations.

Keep detailed task contracts in `gamedev-dev-task/1` rather than duplicating them into project state. Store evidence against exact commits/builds. Never store credentials or private keys.

### Learning loop

1. After a verified task, record the observed problem, root cause, fix, applicable context and evidence reference in the project lesson log.
2. Mark lessons as project-specific until repeated or independently confirmed.
3. A shared lesson requires evidence, a stated reuse boundary and review. It is proposed, not silently written into Skills.
4. Skill, schema or router changes require a separate commit, tests and routing evaluation.
5. Preserve failed approaches when they explain a real regression; do not turn one anecdote into a universal rule.

Shared knowledge remains proposal-only until a separate evidence-backed review approves it. This creates compounding project knowledge without uncontrolled self-modification or cross-project contamination.

## Work-order and integration protocol

Each worker receives one `gamedev-dev-task/1` work order containing:
- project commit and design handoff revision;
- objective, requirement IDs, priority and risk;
- included and excluded scope;
- exact files/systems owned;
- dependencies and interface assumptions;
- acceptance and verification commands;
- rollback point and required evidence.

Rules:
- One writer per file at a time.
- No parallel work on shared scene files, project settings, save schemas, shared registries or manifests unless the host provides safe conflict isolation and a defined merge owner.
- Workers report implementation status; only the coordinator reports integrated milestone status.
- Integrate in small batches. Run the affected tests after each integration, then the full relevant suite before milestone sign-off.
- Failed or incomplete worker output is not merged merely to preserve parallel progress.

## Tool and model capability registry

At project start, discover rather than assume:
- repository/file/shell/version-control access;
- engine CLI and exact version;
- live editor/scene inspection and runtime control;
- screenshot/video capture and visual comparison;
- image generation/editing and asset normalization;
- music/SFX generation, stems, playback and listening;
- target-device access, profiling and packaging;
- subagent isolation and worktree support.

For each capability record AVAILABLE, LIMITED, BLOCKED or NOT ASSESSED, its version/limits, authorization and evidence. Route work by demonstrated capability and cost. A tool's presence does not prove the quality of its output.

## Host capability routing

At intake, inspect the current host's actual tool registry and installed Skill catalog with `host-capability-routing`. Read mandatory provider prerequisite Skills and inspect exact tool schemas before invocation. Record a timestamped `gamedev-host-capabilities/1` snapshot when useful. The snapshot distinguishes discovered, schema-inspected, invoked, output-verified, runtime-verified and human-reviewed states; it is not a permanent guarantee that a connector remains available.

Route optional image, audio, video, 3D, UI design, browser QA, engine runtime, device and packaging providers by measured quality, cost, privacy, rights, latency and verification. No fixed provider roster is assumed. Paid batches, external upload of private assets, account connections and public deployment remain inside explicit authorization boundaries. See [Host Capability Routing](HOST_CAPABILITY_ROUTING.md).

## Quality and performance metrics

Compare the orchestrator with direct single-agent execution on the same project, task, model/tool permissions and time budget. Measure:
- time to first valid playable build;
- time to first approved presentation-first slice;
- task completion and design-handoff coverage;
- regressions, integration conflicts and rework;
- visual/audio scorecard and human playtest outcomes;
- evidence completeness and false PASS/unsupported claims;
- token/API/tool cost and user interventions;
- build reproducibility and target-device results.

Do not claim the team is faster or better because it has more agents or Skills. Retain Mode A when team coordination does not improve measured outcomes.

## Safety and authorization

- Read-only audit before edits on an unknown project.
- Preserve dirty working trees and player saves.
- No unapproved engine migration, destructive migration, dependency installation, public upload of private assets or paid-service switch.
- No store submission, external publishing, account action or deployment without explicit authorization.
- If a required tool or device is absent, report BLOCKED or NOT ASSESSED and continue independent work where safe.

## Executable handoff

Use the [scoped batch commands](COORDINATION.md) for a clean local Git project when exact file ownership is known. This verifies candidate bytes without granting shared write access or inferring approval. The host still owns isolation, review assignment and the decision to integrate.
