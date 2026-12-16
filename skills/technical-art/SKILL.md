---
name: technical-art
description: "Implements and validates rendering, shaders, lighting, particles and visual effects within device budgets. Use for scene appearance or rendering effects. Not for creating source-art families, UI flow design or an engine API fix without the relevant adapter."
---

# Technical Art

## Purpose
Translate an approved visual target into performant real-time presentation using the actual renderer and device constraints.

## Required inputs
- Approved visual target and scene/route.
- Exact engine, renderer, version, settings and target hardware class.
- Existing material/shader/effect implementation.
- Repeatable capture route and visual/performance inspection tools.

## Procedure
1. Inspect actual scene, renderer, project settings and target device. Do not infer support from feature names.
2. Identify the required player-visible cue: depth, wetness, glow, silhouette, weather, atmosphere, contact or motion.
3. Compare simple candidate techniques. Prefer painted, baked, screen-space or low-cost approaches when they meet the target.
4. Implement a representative sample before scaling. Keep material, shader parameters and effect ownership explicit.
5. Check clarity during camera pan and busy scenes: actor overlap, foreground separation, telegraphs, UI contrast and effect stacking.
6. Profile a repeatable route on the least capable available target. Measure frame time, CPU/GPU cost, memory and overdraw where possible.
7. Provide scalable settings/fallbacks while preserving the essential visual cue.
8. Compare matched captures and performance before/after. Record renderer, settings, device and build identity.

## Output
Technique choice, reusable implementation, renderer/device assumptions, matched captures, performance evidence and fallbacks.

## Boundaries
- Approved art direction remains authoritative.
- Do not add costly effects without measuring target impact.
- Shader compilation/headless success does not prove visual quality.
