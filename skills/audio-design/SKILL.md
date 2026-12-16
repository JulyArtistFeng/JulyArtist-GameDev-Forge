---
name: audio-design
description: "Designs and implements game music, sound effects, ambience, adaptive music, bus routing and mix validation. Use for audio systems, transitions, SFX variation and audio polish. Not for a single engine API error, unrelated standalone music or changing approved game direction."
---

# Audio Design

## Purpose
Make music, ambience, voice and effects an intentional system that communicates state and remains controllable across target devices.

## Required inputs
- Approved audio direction, gameplay states and important player events.
- Target platforms, engine/middleware version and existing mixer layout.
- Existing audio assets and rights information.
- Real playback/capture path for listening where available.

## Procedure
1. Inventory sources and triggers. Route each source to Music, SFX, Ambience, UI, Voice or another justified bus. Find sources bypassing volume controls.
2. Define audio states: exploration, combat, boss, danger, victory, defeat, dialogue, pause and transitions as applicable.
3. Specify transitions: crossfades, stingers, layers or bar-aligned changes according to musical material.
4. Specify sound roles and variation. Critical cues must be distinguishable; repeated effects should not fatigue.
5. Implement routing, volume sliders, mute, ducking, pause/focus behavior using detected engine/middleware version.
6. Record each asset in game-audio-manifest/1: source, license, AI disclosure, duration, sample rate, channels, loop, bus and review state.
7. Validate missing files, loop points, clipping, duplicate playback, mute/slider behavior, transitions and restart/focus behavior.
8. Listen to the actual mix or real capture. Review quiet and busy moments, dialogue overlap, critical cues, loop seams and transitions. Measurements support listening; they do not replace it.
9. Review on target device when available. Otherwise mark that dimension NOT ASSESSED.
10. Approve only when asset hash, rights/disclosure, playback and mix reviews pass.

## Output
Audio state map, bus/mix specification, routing/transitions, asset manifest, rights records, playback/mix evidence and untested devices/cues.

## Boundaries
- Do not use copyrighted music or recordings without rights.
- A file, waveform, successful import or headless playback flag does not prove audio quality.
- Never use placeholder music or generic temporary loops in a player-ready demo.
- If generation, playback or listening tools are unavailable, state the limitation.
