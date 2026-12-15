---
name: performance
description: "Profiles and improves game performance against an explicit target device and workload. Use for low frame rate, stutter, memory growth, load hitches, build-size limits, battery/thermal concerns or a performance budget. Not for optimizing from anecdotes or desktop measurements presented as mobile proof."
---

# Performance profiling and optimization

## Required inputs

- Target platform/device and agreed performance budget, or an explicit statement that these are undecided.
- Reproducible route/scene, build configuration, test data and available profiler.

## Procedure

1. Define the budget and workload. Convert frame rate to frame-time budget where relevant; include memory, load time, input latency, package size, battery or thermal constraints only when they matter to the target.
2. Reproduce the worst relevant moment with a fixed route, seed and content state. Record the exact build and device.
3. Profile a release-like build on the target hardware where possible. Separate CPU, GPU, memory, I/O, synchronization, asset loading and frame pacing. Do not infer GPU cost from CPU timings.
4. Capture baseline distributions (typical, p95/p99 or worst-case samples), not only a single FPS number.
5. Form one measurable hypothesis. Change one major variable at a time and rerun the same route under comparable conditions.
6. Preserve visual/gameplay intent. If an optimization changes readability, responsiveness or effect meaning, report the trade-off and seek approval.
7. Add a repeatable performance check or budget monitor when it can reliably detect regression.
8. Report measured improvement, variance, device/build details, remaining headroom and untested platforms.

## Boundaries

Never assume 60 FPS, a desktop GPU, a fixed mobile device, or an engine profiler. Never claim a mobile result from desktop/browser emulation. If target hardware is unavailable, mark device performance NOT ASSESSED.
