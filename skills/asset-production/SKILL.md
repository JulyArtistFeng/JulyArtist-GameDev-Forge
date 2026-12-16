---
name: asset-production
description: "Produces consistent, engine-ready game art from an approved visual direction, with asset manifests, provenance and in-game review. Use for sprites, tilesets, portraits, icons, UI art and textures. Not for changing art direction, engine import debugging, UI flow design or audio production."
---

# Asset Production

## Purpose
Turn approved visual direction into consistent, reusable, technically valid production assets. Image generation or sourcing is a production method, not proof that an asset is shippable.

## Required inputs
- Approved art direction/visual target: camera, palette, proportions, scale and target platforms.
- Engine/import profile when known, native display scale and asset dimensions.
- Asset list with states, variants, animation, pivots and collision/use requirements.
- Rights, provenance and AI-disclosure requirements.

## Procedure
1. Inspect existing assets, style references, import settings, naming and in-game scale. Preserve approved direction.
2. Convert direction into concrete invariants: silhouette, view, shape language, palette, edge treatment, value range, lighting, detail density, animation and scale.
3. Create/update a game-art-manifest/1 before batch production. Give each asset stable ID, path, dimensions, frames, pivot, source, rights, production and review state. When one generator script or atlas produces multiple logical assets, add a unique asset_key per output so the source file can be shared without collapsing asset identity.
4. Approve a representative seed asset/style board at actual gameplay size against a real background.
5. Produce related assets as controlled families using approved references. Keep proportions and palette stable.
6. Normalize deterministically: crop, resize, anchor, slice, name, compress, inspect alpha, palette and seams. Validate animation bounds.
7. Import with project-native settings only after engine/version confirmation. Preserve source art.
8. Review in the actual game at native and representative scales: silhouette, legibility, overlap, animation, collision, compression and memory.
9. Record source tool/URL, authorship/generation method, license, attribution, edits and disclosure. Unknown rights remain review_required.
10. Approve only when file hash, technical checks, visual review, non-placeholder status and rights/disclosure review are complete.

## Output
Updated manifest, normalized assets, import settings, preview sheet, in-game captures, provenance/rights and per-asset status.

## Boundaries
- JulyArtist-GDD-Forge/user owns creative direction. Escalate missing decisions.
- Do not include unlicensed art, protected characters, fonts or asset packs.
- A concept image, contact sheet or unimported sprite is not a finished game asset.
- Never present temporary greybox art as production art or a player-ready demo.
