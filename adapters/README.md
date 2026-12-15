# Optional engine adapters

Adapters are loaded only after engine detection and exact version confirmation. They supplement the engine-neutral Skills; they do not override project instructions or lock the project to an engine.

| Adapter | Detection marker | Status |
|---|---|---|
| [Godot](godot/ADAPTER.md) | `project.godot` | Documented; runtime verification pending |

Unity and Unreal are intentionally not represented by empty or guessed adapters. Add each only when its command set, version policy and clean-checkout/negative tests can be validated against a real project or fixture.
