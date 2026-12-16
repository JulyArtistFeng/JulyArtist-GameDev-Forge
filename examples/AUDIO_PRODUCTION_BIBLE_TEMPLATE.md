# Audio production bible template

> Copy for a specific game and design revision. This is a production reference, not a replacement for the GDD. Remove irrelevant fields with a reason; do not leave core audio identity, rights or playback targets ambiguous.

## 1. Identity and authority

- Project ID:
- Bible version:
- Design revision / handoff ID:
- Audio-direction owner:
- Production owner:
- Approval status: DRAFT / REVIEW / APPROVED
- Approved by / date:
- Sonic identity in one sentence:
- Intended emotional response:
- Audio non-goals (what this game should not sound like):

## 2. Musical grammar

- Instrument / timbre palette:
- Tempo range and rhythmic feel:
- Harmonic language / tonal center:
- Melodic and textural approach:
- Density and energy range:
- Acoustic / electronic / hybrid character:
- Use of silence and negative space:
- Rules that keep different cues recognizably part of one game:

## 3. Signature motif system

| Motif ID | Musical/rhythmic idea | Meaning / player association | Instrumentation | Variations / transformations |
|---|---|---|---|---|
| Main identity |  |  |  |  |
| Exploration / calm |  |  |  |  |
| Tension / danger |  |  |  |  |
| Resolution / victory |  |  |  |  |

- Motif interval/rhythm description or score reference:
- Which motifs may overlap:
- Which transformations must remain recognizable:
- Motif use to avoid:

## 4. Cue/state map

| Game state / event | Music cue | Ambience | Critical SFX / voice | Entry / exit condition |
|---|---|---|---|---|
| Boot / title / menu |  |  |  |  |
| Main play loop |  |  |  |  |
| Tension / danger |  |  |  |  |
| Encounter / action |  |  |  |  |
| Result / recovery |  |  |  |  |
| Pause / focus loss |  |  |  |  |

Only include states that exist in the approved design. Intentional silence is a valid authored choice.

## 5. Adaptive transitions and music

| From state | To state | Transition method | Timing / bar rule | Priority / interruption | Recovery behavior |
|---|---|---|---|---|---|
|  |  | Crossfade / stinger / layers / bar-aligned / other |  |  |  |

- Layer/stem synchronization rules:
- Crossfade durations and curves:
- Stinger priority and cooldown:
- Rapid state-change behavior:
- Pause, resume, scene change and reload behavior:
- Fallback if a cue or stem is unavailable:

## 6. Sound-effect language

| Event family | Transient / attack | Body / tonal character | Tail / space | Variation rule | Priority |
|---|---|---|---|---|---|
| Player action |  |  |  |  |  |
| Interaction / UI |  |  |  |  |  |
| Damage / danger |  |  |  |  |  |
| Environment / ambience |  |  |  |  |  |
| Confirmation / result |  |  |  |  |  |

- Critical cue hierarchy:
- Randomization limits and anti-fatigue rules:
- Spatialization / distance / occlusion rules:
- Dialogue/voice priority and ducking:

## 7. Bus hierarchy and runtime architecture

| Bus | Sources | Volume control | Ducking / sidechain | Pause/focus behavior |
|---|---|---|---|---|
| Music |  |  |  |  |
| SFX |  |  |  |  |
| Ambience |  |  |  |  |
| UI |  |  |  |  |
| Voice |  |  |  |  |

- Master volume / mute:
- Save/load of audio preferences:
- Maximum simultaneous voices:
- Streaming vs memory-loaded policy:
- Event naming and state ownership:

## 8. Mix and target playback

- Project-specific loudness target and measurement method:
- True-peak/headroom ceiling:
- Dynamic-range intent:
- Frequency/space priorities:
- Dialogue and critical-cue intelligibility:
- Codec/export format:
- Mono compatibility expectations:
- Low-volume listening requirement:
- Headphone / desktop speaker / mobile speaker checks:
- Minimum target hardware and audio output path:

Do not copy universal LUFS or peak values without testing the actual mix and delivery path. Record why the project's targets were selected.

## 9. Accessibility and player controls

- Separate Music / SFX / Ambience / Voice / UI controls:
- Mute behavior:
- Caption or visual alternative for essential audio cues:
- Reduced-intensity / reduced-dynamic option:
- Hearing-accessibility considerations:
- Focus loss, pause and background behavior:

## 10. Technical delivery and rights

- Sample rate / bit depth / channel policy:
- Loop points and tail handling:
- Stem/layer naming and synchronization:
- Source project / editable file locations:
- Runtime compression and memory budget:
- Asset manifest IDs and hashes:
- Creator / tool / generation method:
- License, attribution, AI disclosure and redistribution basis:
- Rights review status:

## 11. Golden samples and approval

| Cue / asset family | Golden sample ID/path | Hash | Actual playback evidence | Status / reviewer |
|---|---|---|---|---|
| Signature motif |  |  |  |  |
| Main gameplay cue |  |  |  |  |
| Contrasting cue / variation |  |  |  |  |
| Transition / stinger |  |  |  |  |
| Ambience |  |  |  |  |
| Signature SFX / UI |  |  |  |  |

## 12. Change control

- Change requiring re-approval (motif, state graph, bus hierarchy, mix target, target device, codec, etc.):
- Reviewer / owner / date:
