---
name: asset-production
description: "Builds a consistent, production-ready game-art pipeline from approved visual direction: visual bible, golden samples, asset families, normalization, rights and in-game review. Use for game art production. Not for changing creative canon, UI flow design, audio production or engine API debugging."
---

# Asset Production

## Purpose

Turn approved visual direction into a distinctive, coherent, reusable and technically shippable art system. A generated image or attractive concept is only a candidate; production readiness is established by consistency, in-game readability, reproducibility, rights and review.

## Required inputs

- Approved visual direction or an explicitly delegated art-direction brief.
- Complete relevant design, player journey, camera, viewport and target platform/device class.
- Asset families, states, animation, pivots, collision and use requirements.
- Import/rendering profile where known, memory and performance budgets.
- Rights, provenance and AI-disclosure requirements.

Keep one stable subject and variant ID from world to menu to encounter. Apply the selected shape and colour even when the pose comes from another source. Preserve contact points and visibility across frames. Register unused alternates separately. See [visual targets](../../docs/VISUAL_TARGETS.md#carry-a-design-through-every-appearance).

## Production workflow

1. **Audit the real project.** Inspect existing source art, style references, import settings, naming, camera, scale, palette and runtime captures. Identify style drift, missing families and technical limits before creating new assets.
2. **Create the visual production bible.** Follow `docs/ART_AUDIO_FIRST_PRODUCTION.md`. Define camera/perspective, scale, proportions, silhouette, shape language, palette/value hierarchy, edges, materials, lighting, detail density, animation, VFX, UI, typography, target resolution and performance budgets. Include explicit do/don't examples. Adapt the rules to the actual art medium; never impose pixel art, 2.5D or 3D by default.
3. **Make style exploration inspectable.** Produce original full-frame targets and representative asset studies at the real aspect ratio and gameplay scale. Compare variants against the approved direction. If the direction is absent and not delegated, present a focused proposal for approval rather than silently choosing canon.
4. **Approve golden samples before batches.** Produce one strong sample for each recurring family needed by the first playable journey (for example, character, environment, prop, UI, effect and animation). Review silhouette at thumbnail size and details at native display size, then inspect the assets in the actual scene. Do not batch-generate or commission the full content set before this gate passes.
5. **Establish a repeatable pipeline.** Create/update `game-art-manifest/1`. Give each asset a stable ID, path, dimensions, frames, pivot, source, rights, production and review state. Use unique `asset_key` values when one source produces multiple logical outputs. Preserve editable source files, palette/material/animation templates, import presets and deterministic normalization steps.
6. **Produce controlled families.** Use approved golden samples as visual anchors. Keep silhouette, proportion, camera, palette, material, edge treatment, lighting, animation cadence and detail density consistent. Review a family sheet before importing a large batch; reject outputs that only match the prompt but drift from the actual game style.
7. **Normalize and integrate.** Crop, resize, anchor, slice, name and compress deterministically. Inspect alpha, palette, seams, pivots, animation bounds, sorting/occlusion, collision alignment and memory. Import with project-native settings only after engine/version confirmation; preserve source art.
8. **Review in the running game.** Check native and representative scales, multiple backgrounds, motion, camera movement, overlap, UI readability, effects, brightness/contrast and supported accessibility settings. Compare matched captures with the approved visual targets. Repair, rebuild and replay before approval.
9. **Record rights and evidence.** Record source tool/URL, creator or generation method, license basis, attribution, edits, disclosure, reviewer and hash. Unknown rights remain `review_required`.
10. **Approve or reject explicitly.** An asset is approved only when technical checks, visual review, non-placeholder status, rights/disclosure review and exact-file hash pass. A concept image, contact sheet, flattened screen or unimported sprite sheet is not a finished game asset.

## Output

Visual production bible, approved visual targets, golden-sample set, family templates, source and normalized assets, manifest, import settings, preview sheets, matched in-game captures, review record, rights/provenance and per-asset status.

## Hard gates

- No large asset batch before golden samples pass.
- No player-facing demo with disposable art or unreviewed critical assets.
- No content-scale milestone before the art/audio production gates in `docs/ART_AUDIO_FIRST_PRODUCTION.md` pass.
- Reopen visual approval after a material change to camera, scale, palette, rendering, lighting, UI or target platform.

## Boundaries

- JulyArtist-GDD-Forge/user owns creative direction unless the user explicitly delegates the decision. Escalate missing or conflicting direction.
- Do not include unlicensed art, protected characters, fonts or asset packs.
- Never use an image prompt as a substitute for in-game review.
- Never present temporary greybox art as production art or a player-ready demo.
