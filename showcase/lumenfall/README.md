# LUMENFALL — The Last Tide

A small, original browser-playable exploration game used as the first runnable production proof for JulyArtist-GameDev-Forge.

## Play locally

No game engine or external runtime assets are required.

From the repository root:

```sh
python -m http.server 4173 --directory showcase/lumenfall
```

Open `http://127.0.0.1:4173` in a modern browser. Audio begins only after the player starts the journey, in accordance with browser autoplay restrictions.

## Objective

Find all three echo fragments across the quiet archipelago, then reach the beacon on the far island and awaken it. Avoid the drifting wisps. The light pulse briefly stuns nearby wisps; a dash provides a quick burst of movement and a short invulnerability window.

## Controls

| Action | Keyboard | Touch |
|---|---|---|
| Move | WASD / arrow keys | Direction pad |
| Dash | Shift | Dash button |
| Light pulse | E | Pulse button |
| Awaken beacon | F | Awaken button appears when in range |
| Pause / resume | Escape | Pause button |

## Production notes

- Canvas illustration and animation are authored in `game.js`.
- Ambient music and one-shot cues are synthesized with the Web Audio API after user interaction.
- The game loads no remote fonts, images, audio, analytics, trackers or third-party runtime assets.
- The game uses a fixed 960 × 540 logical world and responsive presentation.
- `window.__LUMENFALL__.snapshot()` exposes a read-only test snapshot. It does not mutate game state.

## Browser verification

The Playwright suite lives in `tests/browser/lumenfall.spec.js`. It covers the keyboard-driven objective-to-ending route, pause/resume, mobile touch movement, page errors and unexpected external requests. CI results are authoritative for the exact commit that ran them; a test file existing is not itself a passing test result.

## Quality boundary

This is a compact workflow demonstration, not a commercial-quality or AAA claim. The repository can verify the implemented browser journey and code contracts. Human art-direction approval, human listening review, external player feedback, accessibility review by disabled players, physical mobile-device performance and public hosting remain separate gates and must not be marked passed without evidence.
