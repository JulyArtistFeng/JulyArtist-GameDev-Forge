# From the whole design to playable screens

## When this runs

Run after reading the complete relevant design and amendments, before feature coding, asset batches or a broad visual redesign. A small bug fix may reuse a still-current target for the affected state. For a rules-only or text-only request, a user who declined images, or a game without visual output, respect that boundary. Design-only authority allows reference views within the requested design artifact. It does not authorize editing a game project or publishing art.

## Make the pictures first

1. Trace an actual route through the design, appendices, content catalogues, saved state, platform and control scheme. Inspect late-game limits as well as the initial inventory. Make a list of screen states from what the player can do. Include the outdoor and interior world where present, exploration and a response, a representative operation such as inventory, the primary encounter or puzzle, and its outcome and recovery. Include disabled, empty, overloaded, retry, confirm, resume or other consequential states. Use the equivalent moments in the actual genre. Do not add a battle to a cooking game for coverage.
2. Establish the source for each decision. A user may prefer the layout of one image and the palette of another. Preserve explicit constraints such as one health colour across factions even if a reference differs. Compare relevant public examples if useful and permitted. Record what is learned from hierarchy, camera, timing, feedback or affordance. Track source, rights and restrictions separately for reference and production. Never assume that an online screenshot licenses inclusion of its art, type or audio. Do not make the user collect examples for routine decisions.
3. Generate original, inspectable full-frame **images** at the target aspect ratio before development. Use an appropriate available image tool or render a design-only composition with actual licensed artwork, typography, icons and the intended controls. Show the art and UI together at real scale. A contact sheet can present variants if individual frames remain inspectable. A prompt list, text alone, geometry-only wireframe or isolated sprite sheet leaves this step open. If one generator fails, use a different available composition route. If no route exists, identify the missing state and continue independent authorized work. Never label prose or an old build as the new image.
4. Open the images. Compare focus at thumbnail size and detail at actual resolution. Reject drifting perspective, wrong count or orientation, misleading state colours, unused controls, unclear hit areas or unreadable lettering. Regenerate or recompose the offending view. Record a short selected direction and any intentional departures, identify the art that still must be made, and proceed autonomously unless the user requested approval or a real decision is blocked. The selected views are targets. Approval cannot be inferred from silence.
5. For each reference and selected view mark the viewport, safe area, horizon, contact points, occupied silhouette height and width (exclude atlas padding and aura), opposing groups, relative scale by depth, overlap order and free room for effects. Measure **icon ink**, transparent margins, text ink height, font family, weight, spacing, baseline, numbers, frame thickness, highlights, status pitch and bars separately from their slots and interaction bounds. Share colour and typography decisions across views. Match visible glyphs, not the nominal font size. Record units and tolerances and the reason for accessibility deviations. If a generated view drifts, keep the user's measured targets authoritative.
6. Do the data check below. Hand off the images, active revision, notes and constraints alongside the design. Reopen only affected views after camera, player-count, typography, capacity or style changes. Inform the next implementer in the project entry or task itself so this procedure survives a change of tools.

## Design for actual occupancy

Read initial, typical, peak, expansion, stack, charge and uniqueness limits. Differentiate slots from item count, entire inventory from filtered results and a slot from one use. For a collection, fit the usable bounds after rails and details. Compute visible rows and columns, page count, residual rows and hit sizes. A handful of starter objects cannot set long-term capacity. Show a sparse and a representative dense state. Keep true art at inspection size in the details pane. Define navigation between pages, last slot, filtering, reordering, empty result, cancellation, focus after use and overflow behavior for each supported device. Preserve durable IDs. Test the longest locale, maximum digits, larger text and the smallest supported window. Also apply this to parties, skill lists, shop stock, quest logs, status rows, multiple damage events and save lists where relevant.

For example, a catalogue showing two tutorial items has 40 slots and later 80. Five columns and four rows fit 20 entries. Provide two then four pages. Exercise 0, 1, 19, 20, 21, 40 and 80 occupied slots plus rejected overflow. Open page two, move one entry back, filter to zero, cancel a drag, use the last stack, reload and recheck its identity. An automatic scroll list can be preferable. The rule is to accommodate the declared data and player actions. No particular grid, theme or count is universal.

## Implement and compare

Decompose each selected view into scene, layers, pose library, independently drawn controls, typography, state, effects and sounds. Keep mutable text, counts, targeting and action availability live. Carry frame anchors through movement, aim and contact. A painted backdrop may be a production asset. Flattening the whole screen with simulated clicks cannot deliver the underlying features.

Play the real route from entry. Compare a matched build frame against each target using the same viewport, drill state and camera. Compare visible bounds, density, text and hit regions independently. Check hover, keyboard/controller focus, cancellation, loss of focus, repeated use, save/reload and the neighboring route. Inspect moving footage and sound on trigger, hit, recovery and idle. Document observations, repair discrepancies, rebuild, then replay before expanding. Keep target images, synthetic capacity fixtures, real gameplay captures and human evaluations separate. A static composition cannot prove motion or responsiveness.

## Optional exchange file

Use the existing project format when it carries these facts. For a portable sidecar, both Forge repositories accept the same `visual-targets/1` and `visual-review/1`. Keep the design handoff and development task versions unchanged. Run these read-only commands from either repository.

```sh
python scripts/visual_targets.py art/desk.png --describe
python scripts/visual_targets.py art/targets.json
python scripts/visual_targets.py art/targets.json --review captures/review.json
```

Example fields below are illustrative. Replace digest placeholders with the 64-character SHA-256 of the actual bytes. Paths are relative to the containing manifest, stay local to its directory tree and use PNG for this checker. Other image formats can use a project-native review.

```json
{
  "format":"visual-targets/1","revision":"design 3","scope":"book selection",
  "direction":"ink on ivory","required":["desk"],
  "screens":[{
    "id":"desk","png":"desk.png","sha256":"TARGET_IMAGE_HASH","canvas":[1600,900],
    "intent":"Find a recipe","action":"Select a book and read its preview",
    "source":"original study after reviewing the catalogue design",
    "type":"licensed serif, 24 px baseline grid","icons":"48 px ink in 64 px slots",
    "interface":"light paper, dark focus edge","review":"detail column kept clear",
    "metrics":{"icon_width":[48,3],"label_height":[21,2]},
    "collection":{"basis":"shelf design","initial":40,"maximum":80,"visible":20,
                  "overflow":"pages","control":"page buttons and shoulder keys"}
  }]
}
```

A collection is required for capacity-sensitive screens only. Values are positive slot counts. Overflow is pages, scroll or fixed. For unbounded collections use a documented stress sample and label it as such in basis. On a contact sheet add crop as [left, top, width, height] in source pixels. Metrics are [target, absolute tolerance] in the declared canvas or named units. Use nonnegative finite values. Scale the measured coordinates back to that canvas after removing any display letterbox.

```json
{
  "format":"visual-review/1","targets_sha256":"TARGET_MANIFEST_HASH","build":"build-id",
  "screens":[{
    "id":"desk","png":"desk-live.png","sha256":"CAPTURE_IMAGE_HASH",
    "route":"Open desk, next page","input":"mouse, shoulder key, cancel",
    "observation":"last slot and long title visible","verdict":"reviewed",
    "measured":{"icon_width":47,"label_height":21},
    "counts":[0,1,19,20,21,40,80],"boundary_evidence":"catalogue test run and overflow log"
  }]
}
```

The checker verifies PNG container headers and CRC, aspect, file hashes, declared coverage, collection samples and reported measurements. It cannot decode or judge art, infer undeclared states, authenticate a capture, detect recompressed substitutions, determine rights, read evidence prose or prove that a user played. Open the images and inspect the evidence. Keep failed attempts outside the passing report with reasons. Avoid publishing private briefs, prompts, art or game builds as Skill examples.
