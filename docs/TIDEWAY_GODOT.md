# Tideway project replay

The game compiler takes a tideway/1 brief. It embeds the solved levels as data, without inserting user strings into executable code. The default brief has eight stages. The generated project includes a main scene, music-note synthesis, mouse and keyboard interaction, a hint system, a replay loop and a Linux PCK preset. Open the project in Godot 4.8 to edit or run it. A PCK alone is not a native executable.

To reproduce the installed-engine test on Linux, use a trusted installed Godot 4.8 editor and Git. Run from the repository root.

```sh
export FORGE_GODOT_VERSION="$(godot --version)"
python -m unittest discover -s tests -p 'test_tideway_godot.py' -v
```

The test generates a fresh project, creates a temporary Git commit, imports it and drives the game's pointer handler through eight stages. It checks premature arrival, hint selection, first move, synthesis, undo, completion and replay. It then exports a PCK, removes the temporary source checkout and repeats the journey. The stage count, per-stage light counts and content digest must agree. Only headless runs with FORGE_TIDEWAY_TEST=1 start the automated player. Interactive launches never use it.

The default Python jobs compare the embedded level bytes with the HTML and check input handling. Without an installed editor the engine test is skipped. Scripted input bypasses OS event delivery. This test does not assess fonts, visual composition, audio playback quality, independent player experience, native platform packages or target hardware.
