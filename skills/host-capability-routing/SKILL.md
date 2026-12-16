---
name: host-capability-routing
description: "Discovers the current agent host's actual tools, installed specialist Skills and execution limits, then selects a safe, cost-aware production toolchain. Use for capability discovery, provider selection or toolchain planning. Not for implementing a known bounded task with an already selected tool."
---

# Host Capability Routing

## Mission

Make the production orchestrator capable of using the best tools and specialist Skills actually available in its current host, without assuming that a provider, model, engine, connector or subagent exists.

This Skill discovers and routes capabilities. It does not generate assets, write game code, author the GDD or replace the relevant production specialist.

## Required inputs

- The requested game-production task or milestone.
- The current host's tool registry and installed Skill catalog, where exposed.
- Project constraints: approved design, target platform/device, privacy, budget, engine and delivery format.
- Authorization boundaries for paid calls, external uploads, account connections and publishing.

If a registry or catalog is not exposed, mark that dimension NOT ASSESSED. Do not infer availability from brand names or past sessions.

## Procedure

### 1. Discover the current host

- Inspect the actual tool registry exposed by the host and record exact tool names and supported operations.
- Inspect installed Skills and their descriptions. Read each relevant Skill's mandatory prerequisite or provider instructions before using its tools.
- Inspect model choices and genuine subagent/worktree support only when the host exposes them.
- Distinguish a Skill description, a connected account, an available tool and a successfully invoked capability. They are different states.

### 2. Build a capability snapshot

Use `gamedev-host-capabilities/1` and `schemas/host-capability-registry.schema.json`.

For every relevant capability record category and stable ID; exact provider/tool name; prerequisite Skill URI(s); version and visible limits; cost class; data handling; status (AVAILABLE, LIMITED, BLOCKED or NOT ASSESSED); verification level; and evidence references.

Never store API keys, tokens, credentials, private URLs or unnecessary user data.

### 3. Match tools to the production task

Consider only capabilities needed for the next milestone:
- code authoring, repository and version control;
- engine/editor runtime and scene inspection;
- image, sprite, animation, texture and VFX creation;
- music, SFX, ambience, stems, mixing and actual playback;
- 3D modeling, rigging and animation;
- UI/UX design and prototyping;
- browser/engine automation, screenshots and gameplay capture;
- target-device profiling, packaging and release;
- optional specialist agents, context isolation and worktrees.

Select the smallest toolchain that can produce and verify the required output. Prefer a single coherent asset pipeline over sending the same asset through multiple generators without a reason.

### 4. Evaluate candidates

Compare output quality, consistency, controllability, editability, engine compatibility, cost, quotas, rate limits, retries, latency, data retention, external upload, account permissions, commercial-use terms, provenance and reproducibility.

Do not choose a tool solely because it is popular, connected or described as powerful. A tool's presence is not proof of output quality.

### 5. Respect authorization

- Do not connect accounts, install plugins, switch to a paid provider or purchase credits on the user's behalf.
- Before a substantial paid/quota-heavy generation batch, summarize visible cost/credit implications and obtain approval when the cost is not already authorized.
- Do not upload private source code, project files, user data or unreleased assets to an external provider unless the user has authorized that data flow.
- Publishing, store submission, deployment and external account actions require explicit authorization.
- If pricing, rights or data handling cannot be established, record UNKNOWN and choose a safer alternative where possible.

### 6. Invoke and verify

- Inspect the exact tool schema before calling it. Use the exact discovered tool name and arguments; never invent an action or parameter.
- Load the mandatory provider Skill before the call.
- Validate returned files, dimensions, formats, importability, duration, stems, hashes and provenance as applicable.
- Inspect assets at actual in-game scale and in the actual scene/mix.
- Run the actual game journey for engine/runtime work. A successful generation response, file import or headless build is not player-experience proof.
- Human art/audio approval, listening review and player feedback must be recorded separately from AI self-review.

### 7. Route to the right specialist

Once the toolchain is selected, hand the task to the relevant internal specialist Skill (asset-production, audio-design, technical-art, game-ui-ux, implementation, test-engineering, gameplay-verification, performance or build-release). Keep one owner for each output and one owner for shared project settings/manifests.

If the chosen tool is unavailable or fails, use a verified fallback or mark the task BLOCKED. Never simulate an invocation or pretend an artifact was produced.

## Output

Return a compact capability decision containing:
1. Required capabilities for this task.
2. Actual available/limited/blocked/not-assessed candidates.
3. Selected toolchain and why it wins on quality, cost, privacy and verification.
4. Prerequisite Skills read and exact tools selected.
5. Authorization required before paid/external actions.
6. Expected outputs and how each will be verified.
7. Fallback and unresolved limitations.

Store a project-specific snapshot only when it will help future sessions. Re-inspect volatile tool availability each session; do not treat a past snapshot as proof that a tool remains connected.

## Non-goals

- Do not create a competing GDD or change approved design canon.
- Do not create a permanent fixed provider roster.
- Do not equate more tools, more agents or more generated assets with better production.
- Do not claim model benchmarks, listening reviews, human playtests or target-device results without evidence.
