# Host capability routing

## Why this exists

A production agent should not be limited to the tools bundled in its own Skill repository. It should discover the current host's installed specialist Skills, connected tools, model options and execution interfaces, then use only capabilities that are genuinely available and authorized.

The routing layer is provider-neutral. A host may expose image generation, audio tools, 3D tools, a design environment, browser automation, an engine editor bridge or subagents; another host may expose none of them. The workflow must adapt rather than pretending every environment is identical.

## Discovery levels

| Level | Meaning | What can be claimed |
|---|---|---|
| NOT ASSESSED | The host does not expose enough information | No availability claim |
| DISCOVERED | A catalog entry or Skill description exists | Candidate exists in catalog only |
| SCHEMA INSPECTED | Exact action and arguments are known | The action can be invoked safely |
| INVOKED | The tool returned a result | Invocation succeeded or returned a failure |
| OUTPUT VERIFIED | Returned artifact was inspected and validated | Artifact meets named structural checks |
| RUNTIME VERIFIED | Artifact was exercised in the real game/build | Named runtime checks passed |
| HUMAN REVIEWED | A human reviewed the actual output | Only the recorded review dimensions pass |

A connected provider is not necessarily a callable tool. A callable tool is not necessarily a quality-approved production pipeline. A generated asset is not a playable game.

## Capability categories

The registry supports code, engine runtime, image/sprite/animation, audio/music/SFX, video, 3D, UI design, browser automation, gameplay capture, device testing, packaging, version control, model selection, subagents, worktrees and other host-specific capabilities.

## Selection policy

1. Use the current host's actual catalog, not memory or assumptions.
2. Read mandatory prerequisite Skills before invoking a provider.
3. Choose the smallest toolchain that covers the next milestone.
4. Compare quality, consistency, editability, compatibility, cost, latency, privacy, rights and verification.
5. Keep external uploads, paid generation, account connections and publication inside explicit authorization boundaries.
6. Keep source/provenance, hashes, prompts, parameters and review state with every production asset.
7. Verify the result in the actual engine and player journey. Do not count successful tool calls as quality gates.

## Cost and privacy

Prefer local or already authorized tools when they meet the quality bar. Use external generation when it materially improves the artifact and the data flow is authorized. Batch generation should follow a reviewed golden sample; avoid spending credits on unapproved styles or duplicate outputs.

If cost, commercial rights, retention or external data handling are unknown, record UNKNOWN rather than inventing assurances. The agent must not install/connect services or switch paid providers without user action/approval.

## Persistence

A project may store a snapshot at `.gamedev-forge/evidence/host-capabilities.json` using `gamedev-host-capabilities/1`. It is evidence of what was discovered at a specific time, not a permanent guarantee. Re-inspect volatile host tools and connections at the start of a new session.

## Current limits

This repository defines the discovery, routing and validation contract. Actual availability depends on the host running the Skill. Static repository tests do not prove that an AI model can discover every tool, invoke every provider or judge resulting media quality. Those claims require intended-host evaluation and real project evidence.
