# Asset rights and provenance

## License scope

The original materials in this repository are released under the MIT License. See the root `LICENSE` file for the complete terms and copyright notice.

The MIT grant applies to original JulyArtist-GameDev-Forge materials in this repository. It does not relicense third-party repositories, documents, code, assets or other materials merely linked, named or referenced here. Their own licenses and terms continue to apply. Third-party names and trademarks are not granted by this license.

## Purpose

Track the origin, permissions and review status of game-project assets created, commissioned, generated, purchased or supplied by the project owner. This policy applies to art, animation, audio, music, fonts, models, textures, source files and other shipped media.

## Required asset record

For every shipped or candidate asset, record as applicable:

- stable asset ID and exact source/output paths;
- creator, supplier or generation method;
- source URL or purchase/commission reference where applicable;
- license, permission, attribution and redistribution requirements;
- edits, derivatives and dependencies;
- AI-generation disclosure where required by platform or law;
- current file hash and the exact build that contains it;
- review state, reviewer and evidence.

## Approval rules

- Unknown or incomplete permissions remain `review_required`.
- A public URL, free download, generated output or successful import does not establish commercial rights.
- Preserve required notices and attribution.
- Do not ship protected characters, unlicensed music, recordings, fonts, models or asset packs.
- Separate technical validation from artistic review and legal-rights review. Passing one does not imply the others.
- Keep source files and reproducible generation parameters where permitted and practical.

## Product and dependency boundaries

The core must not require one model provider, IDE, agent runtime, engine, language, package manager or proprietary command. Optional adapters are selected from the target project's evidence and tested against the stated version.

JulyArtist-GDD-Forge is the design-side product. JulyArtist-GameDev-Forge consumes its approved `gdd-handoff/1` contract while retaining separate repositories and responsibilities.
