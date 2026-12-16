# Art-and-audio-first production pipeline

## Purpose

Establish a distinctive, coherent and technically shippable visual and audio identity before scaling the amount of game content. This pipeline is for commercial-intent projects and player-facing vertical slices. It is engine-, genre-, art-style- and platform-neutral.

The target is not "some attractive concept images and a few tracks". The target is a repeatable production system: approved direction, representative finished samples, reusable source assets, predictable import/mix settings, in-game proof and a review process that can keep later content consistent.

## Authority and non-negotiable rules

- JulyArtist-GDD-Forge and explicit user decisions own the game's creative direction and player experience. GameDev-Forge turns approved direction into production-ready assets and implementation.
- If the art or audio direction is missing, prepare a small, evidence-backed proposal and request the required decision. If the user has delegated that decision, record the chosen direction and rationale; do not silently invent canon.
- Do not scale characters, environments, props, UI, effects, music cues or other content until the production gates below pass.
- A limited internal greybox may test a mechanic or technical risk. It is not a visual/audio milestone, does not pass any art/audio gate and does not authorize content expansion or a player-facing demo.
- Image or music generation is a means of production, not proof of quality, originality, consistency, rights or readiness.
- A self-review by the producing model is useful preflight, not independent human art direction or final listening approval.

## Production gates

### Gate 0 — Approved production brief

Record:
- approved design revision and the smallest representative player journey;
- intended audience, genre promise and emotional tone;
- platforms, aspect ratios, display sizes, input modes and minimum target hardware;
- visual and audio constraints already fixed by the design;
- the content families required by the representative journey;
- technical budgets for memory, loading, rendering, audio voices, streaming and storage.

Do not begin large asset batches or content expansion while critical creative or target constraints remain unknown.

### Gate 1 — Visual and audio production bibles

Create two concise, actionable bibles. They are implementation references, not replacements for the GDD. Start from the [visual production bible template](../examples/VISUAL_PRODUCTION_BIBLE_TEMPLATE.md) and [audio production bible template](../examples/AUDIO_PRODUCTION_BIBLE_TEMPLATE.md), then remove irrelevant fields and fill every applicable decision.

**Visual production bible**
- One-sentence visual thesis and intended player impression.
- Camera, perspective, projection, framing and depth rules.
- World/character scale, proportions, silhouette and shape language.
- Palette, value hierarchy, contrast, outline/edge treatment and colour semantics.
- Materials, texture/detail density, lighting/shading and environmental depth.
- Animation principles: timing, anticipation, transitions, pose readability and looping.
- VFX language: shape, intensity, duration, layering and readability over gameplay.
- UI visual language: typography, icon family, spacing, hierarchy, states and safe areas.
- Target resolutions, native display scale, import/compression rules and device budgets.
- Explicit do/don't examples and known style-breaking patterns.

Adapt these to the chosen medium. Pixel art may need a fixed pixel grid, palette and integer scaling; 2.5D may need camera and depth/occlusion rules; 3D may need model scale, material and lighting rules. None is mandatory for every project.

**Audio production bible**
- Sonic identity: the emotional and recognizable sound of this game.
- Musical grammar: instrumentation, timbre, tempo range, rhythmic feel, harmonic language and texture.
- Signature motifs: melodic/rhythmic cells, their meaning and how they transform across game states.
- Cue map: music, ambience, SFX, UI, voice and silence for the actual player journey.
- Adaptive state graph: entry/exit conditions, transitions, layers, stingers, interruption and recovery.
- Sound-effect language: transient, body, tail, spatial treatment, variation and priority.
- Mix intent: dialogue/cue priority, dynamic range, headroom, platform playback and project-specific loudness targets.
- Accessibility: captions or visual alternatives for essential audio information, plus reduced-intensity options where appropriate.
- Technical rules: buses, voice limits, loop/stream policy, formats, sample rates and memory budgets.

Do not choose arbitrary universal loudness numbers. Set and document targets for the actual game, platform and delivery path.

### Gate 2 — Golden samples

Produce a small, representative set before batch production. Select families from the real game; do not force irrelevant asset categories.

**Visual samples may include:**
- protagonist/player and one contrasting NPC, creature or opponent;
- one representative environment section with foreground, midground and background;
- one prop or interactive object;
- one UI panel and its important states;
- one signature effect and one representative movement/action animation.

**Audio samples may include:**
- the primary musical motif and at least one meaningful transformation;
- one main gameplay cue and one contrasting state cue;
- one transition or stinger;
- one representative ambience bed;
- a small set of signature action, interaction and UI sounds.

Requirements:
1. Samples must follow the approved bibles, not merely share a prompt or colour.
2. Review them at actual in-game size and in the real scene/mix.
3. Preserve editable/source material and reproducible production settings where available.
4. Record stable IDs, hashes, provenance, rights, disclosure and review state.
5. Revise until the samples establish a repeatable quality bar.

**No bulk generation, outsourced batch order or large content pass before the golden samples are accepted.**

### Gate 3 — Presentation-first playable slice

Build one deliberately small, complete player journey using the golden samples:
- clean launch and first impression;
- one representative play space or screen;
- the core player action and its feedback;
- at least one meaningful state change;
- a result, recovery or return path;
- final art, UI, music, ambience and critical SFX for that journey.

Review the running build, not only source files or mockups. Match the target camera, viewport, input and hardware class. Capture the actual game and listen to the actual mix.

A public demo cannot use knowingly disposable art, placeholder music or unreviewed critical presentation. If the slice is not ready, keep it internal and label it accurately.

### Gate 4 — Lock the production system

Before content scale, freeze and document:
- approved visual/audio bibles and reference targets;
- golden samples for each recurring family;
- naming, IDs, source formats, file structure and manifest conventions;
- art templates, animation conventions, import/compression presets and export steps;
- audio cue naming, event/state IDs, bus hierarchy, loop points, stems/layers and mix targets;
- memory, draw-call/overdraw, texture, voice-count, streaming and storage budgets;
- review checklist, owner/reviewer and defect correction process.

The goal is repeatable production without style drift or repeated pipeline reinvention.

### Gate 5 — Controlled content expansion

Only after Gates 0–4 pass:
1. Expand one asset/cue family at a time using approved samples and templates.
2. Validate every asset's technical metadata, rights and manifest status.
3. Run automated checks on every batch and visual/listening spot checks on representative and high-risk items.
4. Recheck in-game scale, animation, lighting, camera, mix and performance.
5. Keep rejected assets out of approved builds; never silently downgrade the style to meet volume.
6. Reopen the relevant gate when camera, renderer, art style, audio architecture, target platform or core mix changes.

If a gate fails, stop content expansion, fix the production system and revalidate. Independent engineering tasks may continue when they do not lock in unapproved presentation or multiply content rework.

## Review scorecards

Use a 1–5 score for each applicable dimension and attach evidence. A score of 4 means it meets the approved production target for its intended use; 3 means usable for an internal prototype but not ready for a player-facing slice; 1–2 means reject/rework. Do not average away a critical failure.

**Visual review**
- distinctive identity and consistency with the bible;
- silhouette, composition, hierarchy and readability at native size;
- palette, contrast, material, lighting and detail density;
- animation, motion, transitions and VFX readability;
- UI typography, icon clarity, state differentiation and accessibility;
- correct in-game scale, camera, occlusion and integration;
- target-device performance and technical integrity;
- rights, provenance and required disclosure.

**Audio review**
- recognizable sonic identity and meaningful motif development;
- emotional/gameplay fit and cue-state consistency;
- arrangement, transition timing and seamless loop behavior;
- SFX clarity, variation, spatial intent and priority;
- mix translation at low volume, on headphones, desktop speakers and mobile speakers;
- mono compatibility, clipping/noise, masking and dynamic-range control;
- correct bus, pause, focus, volume, mute and adaptive-state behavior;
- target-device performance, rights, provenance and required disclosure.

For a player-facing slice, every critical dimension must score at least 4 and have evidence. Any severe readability, mix, rights, stability or performance issue blocks the gate regardless of average score.

## Evidence and sign-off

Use the copyable [art/audio gate review template](ART_AUDIO_GATE_REVIEW_TEMPLATE.md). Bind all evidence to the exact design revision, source commit and playable build:
- approved bibles and visual targets;
- golden-sample source files and manifest hashes;
- matched in-game screenshots/video at declared viewport and scale;
- audio cue/state sheet, actual playback/listening notes and mix checks;
- named hardware, output device, settings and unassessed platforms;
- reviewer, date, score, defects and accepted exceptions.

AI may generate drafts, compare variants and perform structured preflight. Final commercial-intent art and audio sign-off requires a human reviewer with the actual game/build and actual playback. If that review did not happen, report NOT ASSESSED rather than PASS.

## Completion rule

A beautiful isolated image, a polished soundtrack file, a passing manifest or a successful import is not enough. The gate passes only when the approved art and audio work together in the running game, meet the declared target constraints, have clear rights and are reproducible by the production pipeline.
