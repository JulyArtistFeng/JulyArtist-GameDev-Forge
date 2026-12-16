# Product boundary and ownership

## JulyArtist-GDD-Forge: design authority

JulyArtist-GDD-Forge owns the player's intended experience and the approved design: creative direction, game rules, progression, content, narrative, dialogue, economy, scope, design QA, and the design-to-development handoff.

## JulyArtist-GameDev-Forge: implementation authority

JulyArtist-GameDev-Forge owns how approved design is implemented and verified in a real project: repository inspection, implementation architecture, task decomposition, code, engine/tool adapters, automated tests, debugging, runtime verification, performance, save/build integrity, and release preparation.

## Non-overlap rules

- JulyArtist-GameDev-Forge may read and index design documents; it does not generate a replacement GDD.
- JulyArtist-GameDev-Forge may identify a missing or contradictory design requirement; it does not invent a design decision to unblock itself.
- JulyArtist-GameDev-Forge may propose a design change with evidence and impact; the user or JulyArtist-GDD-Forge must approve it.
- JulyArtist-GDD-Forge may specify acceptance behavior; JulyArtist-GameDev-Forge supplies implementation and execution evidence.
- JulyArtist-GameDev-Forge reports design deviations to the design owner. It does not rewrite the handoff to make implementation appear compliant.
- Existing code does not overrule approved design. Approved design does not prove code is implemented.

## Authority order

For design intent: explicit current user decision → latest approved design baseline/handoff → earlier approved design documents. For repository mechanics: repository instructions and current project configuration → actual code/build/test behavior → inferred conventions. If these conflict, report the conflict and its scope; do not silently merge them.

## Shared interface

The initial interface is JulyArtist-GDD-Forge's existing `gdd-handoff/1` format. It already provides stable unit IDs, owners, dependencies, artifact hashes, evidence receipts, acceptance, recovery, and target roots. JulyArtist-GameDev-Forge consumes this contract without forking its schema. JulyArtist-GameDev-Forge adds a downstream `gamedev-dev-task/1` execution record for implementation work.
