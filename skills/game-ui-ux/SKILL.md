---
name: game-ui-ux
description: "Implements and verifies game interfaces, menus, HUDs, navigation, focus, readability and accessibility across target devices. Use for player-facing UI flows. Not for rewriting game rules, creating standalone art assets or changing architecture without review."
---

# Game UI/UX Implementation

## Purpose
Implement approved interface behavior so players understand state, find the next action and operate the game with supported inputs.

## Required inputs
- Approved screen targets, interaction rules, data limits and localization requirements.
- Viewports, safe areas, keyboard/controller/touch schemes and accessibility settings.
- UI framework/version, fonts, icons and live data sources.

Use the selected concept directly. Match small details such as panel ends, highlight edges, glyph weight, numeral placement, icon ink and focus outlines. Use reusable layers around dynamic labels and controls. Cost the entire catalogue. One icon plus a live explanation can replace a second full illustration per item. See [visual targets](../../docs/VISUAL_TARGETS.md#carry-a-design-through-every-appearance).

## Procedure
1. Read design and visual targets. Identify consequential initial, typical, peak, empty, disabled, full, error, confirm, cancel, pause, retry and recovery states.
2. Map navigation/focus: entry, back/cancel, confirmation, focus order, modal ownership, controller navigation and touch hit areas.
3. Use live data and real maximum capacities, not only tutorial data.
4. Implement responsive layout against real viewport/safe area. Check long localization, large text, maximum digits, small windows and aspect changes.
5. Keep text, counts, availability, targeting and actions live. Do not flatten interactive screens into images.
6. Verify readability, contrast, icon ink, glyph height and hit bounds at actual display size.
7. Exercise each input mode, focus loss, repeat, cancel, disabled actions, overflow and return navigation.
8. Check accessibility: text scaling, color-independent status, reduced motion/flash where relevant.
9. Capture actual build; report untested devices/input modes.

## Output
Screen/state map, navigation contract, UI implementation, capacity/localization checks, captures, input tests and accessibility gaps.

## Boundaries
- Do not invent progression, economy, combat or quest rules.
- Screenshots do not substitute for interactive UI.
- Do not claim controller/touch/accessibility support unless exercised.
