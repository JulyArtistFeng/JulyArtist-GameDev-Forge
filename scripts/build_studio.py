"""Build a portable game editor from the repository's two playable examples."""
import argparse
import json
from pathlib import Path
from hashlib import sha256

if __package__:
    from .build_tideway import ROOT, generate
else:
    from build_tideway import ROOT, generate


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def render():
    data = json.loads(read("examples/tideway.json"))
    variants = [generate(dict(data, seed=data["seed"] + i))["stages"] for i in range(6)]
    game = read("showcase/lumenfall/index.html")
    css = read("showcase/lumenfall/styles.css")
    js = read("showcase/lumenfall/game.js")
    for source, marker, count in [
        (game, '<link rel="stylesheet" href="styles.css">', 1),
        (game, '<script src="game.js" defer></script>', 1),
        (js, 'hearts: 3', 1), (js, 'player.hearts = 3;', 1),
        (js, '[0, 1, 2].map', 1), (js, ' * 205 * dt', 1), (js, ' * 175 * dt', 1),
        (js, 'player.dashCooldown = 1.25;', 1), (js, 'player.pulseCooldown = 3.2;', 1),
        (game, '<h1>LUMEN<span>FALL</span></h1>', 1),
        (read("recipes/tideway/game.html"), "@@GAME@@", 1)
    ]:
        if source.count(marker) != count:
            raise ValueError("review the studio adapter for " + marker)
    game = game.replace('<link rel="stylesheet" href="styles.css">', '<style>'+css+'</style>')
    game = game.replace('<script src="game.js" defer></script>', '<script>'+js+'</script>')
    assets = dict(game=game, puzzle=read("recipes/tideway/game.html"), variants=variants)
    payload = json.dumps(assets, separators=(",", ":")).replace("<", r"\u003c")
    return read("studio/editor.html").replace("@@BUNDLE@@", payload).encode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = render()
    with args.output.open("xb") as out:
        out.write(data)
    print("Studio build", len(data), sha256(data).hexdigest())
