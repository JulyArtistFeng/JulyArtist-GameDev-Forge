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

Read initial, typical, peak, expansion, stack, charge and uniqueness limits. Differentiate slots from item count, entire inventory from filtered results and a slot from one use. For a collection, fit the usable bounds after rails and details. Compute visible rows and columns, page count, residual rows and hit sizes. A handful of starter objects cannot set long-term capacity. Show a sparse and a representative dense state. Budget one usable icon per entry. Choose live details for function, conditions, effects, source and count. Add an inspection illustration only if seeing additional detail serves a real player decision and fits the production budget. Define navigation between pages, last slot, filtering, reordering, empty result, cancellation, focus after use and overflow behavior for each supported device. Preserve durable IDs. Test the longest locale, maximum digits, larger text and the smallest supported window. Also apply this to parties, skill lists, shop stock, quest logs, status rows, multiple damage events and save lists where relevant.

For example, a catalogue showing two tutorial items has 40 slots and later 80. Five columns and four rows fit 20 entries. Provide two then four pages. Exercise 0, 1, 19, 20, 21, 40 and 80 occupied slots plus rejected overflow. Open page two, move one entry back, filter to zero, cancel a drag, use the last stack, reload and recheck its identity. An automatic scroll list can be preferable. The rule is to accommodate the declared data and player actions. No particular grid, theme or count is universal.

## Carry a design through every appearance

When a user points at several frames, record decisions **by subject, role and state**. Resolve conflicts using the latest explicit instruction. Keep image identity stable across turns with a small local index and a digest per source. Label concept, chosen reference, production layer, archived option, synthetic test and live build separately. Link the actual files in the project entry. If approval was delegated, name the choice and why. Reopen the affected rows when a decision changes. Never infer approval from silence.

| Review | Trace from the design to the build |
| --- | --- |
| Same person, companion or opponent | Use a stable identity and variant key. Follow silhouette, proportions, markings, accessory count, colours and handedness through portraits, world, combat, defeat, recovery, menu, save and reload. Compare each pose at contact size. A new stance need not change the model. Document intended transformations. |
| Framing and animation | Keep the selected lens, foot positions, depth ordering, body visibility and direction. Check anticipation, impact, idle and recovery. Compare the crop and waterline on every large pose. Reject unintentional burial, clipping, sliding and anatomy distortion. |
| Interface family | Inventory the title ornament, corner motif, divider, frame material, icon silhouettes, font, numeral style, baseline, colours, visual sizes, focus, hit areas and sounds. Reuse a common component and tokens. Keep numbers and commands connected to live state. Test every mode that shares this family, including tutorials and retries. |
| World and light | Compare the navigable path, landmarks, scale, density, palette, time and point of view against the chosen direction. Respect the project’s scope. Inspect both stillness and movement, light sources and reflections, transitions and the distinction between screen and world anchors. |
| Workload and scope | Count unique assets, sizes, animation states, translations and variants at full capacity. Reuse motifs and icons. A text detail panel can remove a second illustration per entry. Bind a short demo to its parent stage. A successful subset does not close the full stage. If delivery is organized by area, trace each area to its exit conditions, dependencies and progression data. |

**Direct implementation is the default for a selected, usable concept.** Match the visible details it specifies. Apply project-specific exceptions only to the project that supplied them. Place labeled crops alongside matched views at the same scale. Extract or rebuild reusable layers only where permitted. Preserve the chosen contours, type hierarchy and relative proportions, including small marked regions. Keep an alternate reference for the one quality the user selected. Avoid importing its unwanted identity, content or controls. A rights restriction, performance limit or changed mechanic calls for a documented replacement for that part. A generic style description alone loses these choices.

For example, a field guide can supply the keeper's clothing, a separate drawing the reach pose, and a third view the shelf controls. Set a stable keeper ID. State that the coat in the pose study and the study's oversized labels are excluded. Compare both browsing and checkout. If the live checkout has a different scarf, mark that rule unresolved even if the bounding boxes match. Correct the shared asset, rebuild and inspect both states again.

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

## Optional continuity record

For a project using the sidecar, add a `continuity` object at the root of the targets file. Here is an extension for the desk example. Reference IDs are local and stable. Use real hashes and only local, permitted PNGs.

```json
{
  "basis": "Design 3 and the later decision to use the compact shelf",
  "references": [
    {"id":"compact","status":"active","png":"desk.png","sha256":"TARGET_IMAGE_HASH",
     "origin":"selected desk target","rights":"project artwork"},
    {"id":"old","status":"reserve","png":"scroll.png","sha256":"OTHER_IMAGE_HASH",
     "origin":"prior direction","rights":"internal comparison only"}
  ],
  "rules": [
    {"id":"folio","subject":"catalogue","role":"controls","reference":"compact",
     "states":["desk"],"keep":"folded paper tab, inset title and ochre focus edge",
     "exclude":"painted labels and sample counts"}
  ]
}
```

An active image must supply a decision. A reserve or retired image stays off the target list and cannot define a rule. Use a single authority per state, subject and role. A single rule may cover many states. Cover every required state. Include identity and presentation separately where sources differ. One image can define several roles. Do not re-register identical files under another ID.

With this extension, add `build_sha256` to the review root and add a `checks` array to **each** reviewed screen. A corresponding desk array would be

```json
[{"id":"folio","result":"matched","finding":"Folded tab and inset title remain distinct at page 4. The focus edge tracks keyboard selection."}]
```

Record a concrete finding for each applicable rule exactly once. Keep drift or unavailable observations unresolved. Passing requires a reviewed match for every declared rule. Extra, missing or conflicting entries fail. Attach a failure note and a later recapture for each repair. Do not increase tolerances to pass a failed build.

```sh
python scripts/visual_targets.py art/targets.json --review captures/review.json --build dist/playable.zip
```

Use the same artifact that supplied the runtime, including external content packs if they affect the build. For a multi-file release, hash its complete archive or an independently verified manifest. The optional `--build` reads and compares that file. Omitting it checks the declared digest syntax only. A matching hash cannot establish that a capture came from running those bytes or that a reported observation is true. Inspect the real build and preserve the route. Projects without this extension keep their existing exchange format.
