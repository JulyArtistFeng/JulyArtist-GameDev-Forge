---
name: content-integrity
description: "Validates normalized game-content inventories and cross-file references against project-owned schemas and approved design constraints. Detects duplicate IDs, unresolved required references, declared dependency cycles, localization key drift and missing asset links. Use for content-pipeline QA, data-pack audits or pre-build content validation. Does not invent content rules, rewrite data or decide creative canon."
---

# Content Integrity

## Purpose

Catch content defects before they become runtime bugs or player-facing inconsistencies. Work across quests, dialogue, items, recipes, encounters, maps, abilities, progression tables, localization and asset registries without assuming one universal game data model.

## Authority and inputs

- The approved design handoff and project-owned schemas define valid IDs, relationships, required fields, ordering, localization behavior and intentional exceptions.
- Project-specific extractors normalize source files into the optional `content-integrity-input/1` graph contract. Do not force native project data into a generic schema if that loses meaning.
- Preserve source paths, hashes, IDs and provenance. When a project checkout is available, pass its root using --source-root so actual source bytes and SHA-256 values are verified inside that root. Without it, report hash verification as NOT_REQUESTED. Never silently repair, rename or delete content.
- If a relation's semantics are unknown, do not infer that it must be acyclic or that every asset must be referenced.

## Procedure

1. **Discover the content model.** Read project instructions, handoff, schemas, import/build scripts and existing data validators. Inventory formats, authoritative sources, generated files and ownership.
2. **Define invariants from authority.** Extract stable ID rules, required references, optional references, relation direction, cycle policy, locale fallback rules, asset registry behavior and known intentional exceptions. Cite the exact design/schema source.
3. **Build a normalized inventory.** Use a project-specific adapter to emit entities, references, source hashes, locale key sets, asset IDs and explicit acyclic relation types. Do not infer hidden semantics from field names alone.
4. **Run deterministic checks.** Check duplicate IDs within their declared kind, missing source provenance, unresolved source/target references, explicit dependency cycles, locale key parity under the declared policy, duplicate asset IDs and missing asset references. When source files are available, verify every listed SHA-256 against bytes under the declared project root; reject missing files, hash mismatches and symlink escapes.
5. **Separate severity.** Required unresolved references and cycles in explicitly acyclic relations are errors. Optional unresolved references, unreferenced assets and approved locale fallbacks are warnings or informational findings according to project policy.
6. **Trace every finding.** Include source path/hash, entity or reference ID, rule ID, expected condition, observed condition and owning content pack. Group cascades by root cause without hiding individual broken references.
7. **Assess player impact.** Prioritize progression blockers, broken dialogue/quest branches, missing battle data, incorrect rewards and missing player-facing media before harmless unused content.
8. **Propose bounded repairs.** Identify the owning source and minimal correction. Preserve stable IDs and save compatibility. Any content or rule change that alters approved behavior returns to JulyArtist-GDD-Forge/user.
9. **Re-run and compare.** Validate the repaired pack and all dependent packs. Confirm no IDs, links, locale keys or asset paths were accidentally dropped. Bind the report to the exact commit and source hashes.
10. **Integrate gates.** Run fast structural checks on content changes and full cross-pack checks before release candidates. Cache only by exact source/schema/validator hashes; invalidate on any dependency change.

## Required report

- project commit, design revision, schema/validator version;
- packs and source files inspected with hashes;
- entities, references, locales and assets counted;
- findings with severity, rule, source, IDs, expected/observed and evidence;
- intentional exceptions and why they are valid;
- repair owner, proposed change, compatibility risk and retest;
- PASS/FAIL/BLOCKED/NOT ASSESSED per content family.

## Boundaries

- A clean graph does not prove narrative quality, game balance, localization quality or that every runtime branch is reachable.
- Do not treat all unused assets as defects; record them as review candidates.
- Do not run automatic ID renames or mass localization rewrites without an approved migration plan.
- Do not invent dependency-cycle rules. Only validate relation types explicitly declared acyclic.
