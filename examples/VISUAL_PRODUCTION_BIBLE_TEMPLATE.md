# Visual production bible template

> Copy for a specific game and design revision. This is a production reference, not a replacement for the GDD. Delete irrelevant fields with a reason; do not leave critical decisions ambiguous.

## 1. Identity and authority

- Project ID:
- Bible version:
- Design revision / handoff ID:
- Art-direction owner:
- Production owner:
- Approval status: DRAFT / REVIEW / APPROVED
- Approved by / date:
- Intended player impression in one sentence:
- Audience and genre promise:
- Explicit visual non-goals:

## 2. Visual thesis

Describe the visual identity in 3–6 sentences:
- What should players recognize immediately?
- What emotional tone should the world communicate?
- What makes the visual language distinctive?
- Which elements must remain consistent across all regions, characters and interfaces?

## 3. Camera, framing and composition

- Camera type / projection:
- Perspective and viewing angle:
- Default framing and follow behavior:
- Viewport / aspect ratios:
- World depth, sorting, occlusion and parallax rules:
- Screen-space vs world-space layers:
- Safe areas and reserved UI regions:
- Composition rules for exploration, encounters, dialogue and menus:

## 4. Scale and proportions

- World-unit or pixel-grid convention:
- Character height / width ranges:
- Environment modular grid:
- Prop and interaction scale:
- Collision/visual-boundary relationship:
- Native display scale and integer-scaling policy, if applicable:
- How scale changes with depth or camera distance:

## 5. Shape language and silhouette

- Primary shape language:
- Shape language by character/faction/role:
- Silhouette rules for player, allies, enemies and interactables:
- Outline/edge treatment:
- Minimum separation between overlapping forms:
- Thumbnail-size recognition test:
- Common silhouette/style failures to reject:

## 6. Palette, value and colour semantics

| Token / role | Colour or range | Where used | Contrast / accessibility note |
|---|---|---|---|
| Primary |  |  |  |
| Secondary |  |  |  |
| Accent |  |  |  |
| Background |  |  |  |
| Interaction |  |  |  |
| Danger / warning |  |  |  |
| Success / recovery |  |  |  |

- Value hierarchy:
- Saturation policy:
- Faction/state colour semantics:
- Colour-independent cues for essential information:
- Brightness/contrast checks:

## 7. Materials, lighting and surface treatment

- Material families and visual response:
- Lighting direction, softness and contrast:
- Shadow/contact treatment:
- Texture or pixel-cluster rules:
- Edge sharpness / antialiasing policy:
- Environmental depth and atmospheric treatment:
- Rules for weather, time-of-day and special states:

## 8. Animation and motion

| Subject / state | Required poses or clips | Timing / cadence | Loop / transition rule | Readability requirement |
|---|---|---|---|---|
| Player idle/move |  |  |  |  |
| Main action |  |  |  |  |
| Damage/recovery |  |  |  |  |
| NPC / creature |  |  |  |  |
| Environment |  |  |  |  |

- Anticipation and follow-through:
- Motion arcs and easing:
- Camera response:
- Reduced-motion alternative:
- Animation bounds and pivot convention:

## 9. Visual effects

- Effect shape language:
- Duration/intensity hierarchy:
- Layering and occlusion:
- Gameplay telegraph readability:
- Particle/overdraw budget:
- Flash, shake and accessibility settings:
- Rules for effects over UI and text:

## 10. UI visual language

- Font families, weights and licensing:
- Type scale, line height and baseline:
- Icon family, visual weight and minimum ink size:
- Spacing/grid and panel rules:
- Button/control states:
- Focus, hover, disabled and error states:
- Localization and large-text behavior:
- Small-screen and safe-area behavior:

## 11. Technical and platform performance budget

- Target platforms and minimum hardware:
- Native render resolution / scaling:
- Texture/atlas limits:
- Memory and loading budgets:
- Draw-call / overdraw / shader constraints:
- Animation and effect budgets:
- Compression/import/export settings:
- Fallback quality levels:

## 12. Do / don't rules

| DO — required visual behavior | DON'T — reject these deviations |
|---|---|
|  |  |
|  |  |
|  |  |

## 13. Golden samples and approval

| Asset family | Golden sample ID/path | Hash | In-game review evidence | Status / reviewer |
|---|---|---|---|---|
| Character / creature |  |  |  |  |
| Environment |  |  |  |  |
| Prop / interactable |  |  |  |  |
| UI |  |  |  |  |
| VFX / animation |  |  |  |  |

## 14. Rights and change control

- Reference-only sources and restrictions:
- Production asset sources / licenses:
- AI-generation disclosure:
- Source project locations:
- Change requiring re-approval (camera, palette, proportions, lighting, UI, renderer, platform, etc.):
- Reviewer / owner / date:
