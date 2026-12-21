"""Generate a Godot project with the same stage paths as the browser build."""
import argparse
from base64 import b64encode
from hashlib import sha256
import json
from pathlib import Path

if __package__:
    from .build_tideway import ROOT, generate, no_duplicates
else:
    from build_tideway import ROOT, generate, no_duplicates


def build(brief, output):
    raw = brief.read_bytes()
    if len(raw) > 65536:
        raise ValueError("brief exceeds 64 KiB")
    game = generate(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=no_duplicates))
    data = json.dumps(game, separators=(",", ":")).replace("<", r"\u003c").encode()
    source = ROOT/"recipes/tideway/godot"
    files = {name: (source/(name+".in")).read_text(encoding="utf-8")
             for name in ("project.godot", "main.gd", "main.tscn", "export_presets.cfg")}
    if files["main.gd"].count("@@B64@@") != 1:
        raise ValueError("invalid Godot adapter")
    files["main.gd"] = files["main.gd"].replace("@@B64@@", b64encode(data).decode())
    files["main.gd"] = files["main.gd"].replace("@@DIGEST@@", sha256(data).hexdigest())
    output.mkdir(parents=True, exist_ok=False)
    for name, contents in files.items():
        (output/name).write_bytes(contents.encode())
    return dict(stages=len(game["stages"]), game_sha256=sha256(data).hexdigest(),
                brief_sha256=sha256(raw).hexdigest())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    p.add_argument("--brief", type=Path, default=ROOT/"examples/tideway.json")
    args = p.parse_args()
    print(json.dumps(build(args.brief, args.output)))
