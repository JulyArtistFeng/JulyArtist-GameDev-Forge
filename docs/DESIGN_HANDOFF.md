# JulyArtist-GDD-Forge handoff adapter

## Input contract

The current design-side input is `gdd-handoff/1`, documented in JulyArtist-GDD-Forge `references/66-production-handoff.md` and demonstrated by `examples/handoff/handoff.json`.

A unit includes:

- stable `id` and `owner`;
- `requires` dependency IDs;
- `artifacts` mapping relative file paths to SHA-256;
- optional `evidence` receipt path;
- `acceptance` and `recovery` statements;
- named `targets` selecting required root units.

The handoff checker validates declared paths, hashes, ownership, dependency graph, receipts and scoped targets. It does not prove that a command really ran or that the game is fun. JulyArtist-GameDev-Forge must retain this distinction.

## Consumption procedure

1. Read the manifest and run the JulyArtist-GDD-Forge checker when available. If it is unavailable, report the missing validator; do not silently substitute a different format.
2. Verify the exact handoff revision and all referenced file hashes before planning implementation.
3. Preserve unit IDs and source paths. Map each implementation task to one or more handoff units; do not duplicate or rename the design requirements.
4. Treat a null evidence receipt, stale artifact, unresolved dependency, or BLOCK target as an implementation blocker for the affected scope. Unrelated independent units may proceed.
5. Convert each accepted unit into one or more `gamedev-dev-task/1` tasks. Keep each task small enough to implement and verify.
6. After implementation, return a deviation/evidence report keyed by the original handoff unit IDs.

## Return contract

For each source unit, report:

- source unit ID and exact handoff revision;
- acceptance criterion as written;
- implementation status: not started / implemented / verified / blocked;
- code and data paths changed;
- tests and runtime journey actually executed;
- evidence files and hashes;
- observed deviation, risk, and recovery path;
- whether a design decision must return to JulyArtist-GDD-Forge/user.

A code change that deliberately changes player behavior is a design deviation, not an implementation detail. It must be approved before it becomes the new baseline.
