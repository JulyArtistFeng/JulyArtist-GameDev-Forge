"""Compile a Tideway brief into a self-contained playable game. Python 3.12+."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[1]


def check(ok, why):
    if not ok:
        raise ValueError(why)


def label(value):
    check(isinstance(value, str) and value.strip() and value.isprintable()
          and len(value) <= 12, "expected a visible label of 1–12 characters")


def validate(doc):
    check(type(doc) is dict and set(doc) == {"format", "title", "seed", "stages"}
          and doc["format"] == "tideway/1", "unsupported Tideway brief")
    label(doc["title"])
    check(type(doc["seed"]) is int and 0 <= doc["seed"] < 2**32, "invalid seed")
    check(type(doc["stages"]) is list and 1 <= len(doc["stages"]) <= 24, "expected 1–24 stages")
    for stage in doc["stages"]:
        check(type(stage) is dict and set(stage) == {"name", "size", "lights"}, "invalid stage")
        label(stage["name"])
        n, count = stage["size"], stage["lights"]
        check(type(n) is int and 4 <= n <= 6 and type(count) is int and
              2*n <= count <= n*n-2, "use a 4–6 square grid and 2n to n²−2 lights")


def neighbors(cell, n):
    x, y = cell % n, cell // n
    return [b*n+a for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1))
            if 0 <= a < n and 0 <= b < n]


def solve(cells, n, start, end):
    """Search independently from the generator. A truncated search is never unique."""
    left = set(cells) - {start}
    graph = {i: [j for j in neighbors(i, n) if j in cells] for i in cells}
    route, answers = [start], []
    visits = 0

    def visit(at):
        nonlocal visits
        visits += 1
        if visits > 20000:
            raise OverflowError
        if at == end:
            if not left:
                answers.append(route.copy())
            return
        # A stranded vertex cannot be visited by any continuation.
        if any(not any(j in left or j == at for j in graph[i]) for i in left):
            return
        for nxt in graph[at]:
            if nxt not in left or (nxt == end and len(left) > 1):
                continue
            left.remove(nxt)
            route.append(nxt)
            visit(nxt)
            route.pop()
            left.add(nxt)
            if len(answers) > 1:
                return

    visit(start)
    return answers


def generate(doc):
    validate(doc)
    stages, used = [], set()
    for index, spec in enumerate(doc["stages"]):
        n = spec["size"]
        rng = random.Random(f"{doc['seed']}/{index}/{n}/{spec['lights']}")
        for attempt in range(1200):
            path = [rng.randrange(n*n)]
            while len(path) < spec["lights"]:
                options = [c for c in neighbors(path[-1], n) if c not in path]
                if not options:
                    break
                path.append(rng.choice(options))
            if len(path) != spec["lights"] or tuple(sorted(path)) in used:
                continue
            if len({i % n for i in path}) < n or len({i // n for i in path}) < n:
                continue
            if len(set(neighbors(path[0], n)).intersection(path)) < 2:
                continue
            try:
                answers = solve(path, n, path[0], path[-1])
            except OverflowError:
                continue
            if answers == [path]:
                stages.append(dict(name=spec["name"], size=n, path=path))
                used.add(tuple(sorted(path)))
                break
        else:
            raise ValueError(f"stage {index+1}: no unique layout in search budget, change seed or lights")
    return dict(title=doc["title"], stages=stages)


def no_duplicates(pairs):
    check(len(dict(pairs)) == len(pairs), "duplicate keys")
    return dict(pairs)


def build(brief, output):
    raw = brief.read_bytes()
    check(len(raw) <= 65536, "brief exceeds 64 KiB")
    game = generate(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=no_duplicates))
    template = (ROOT / "recipes/tideway/game.html").read_text(encoding="utf-8")
    check(template.count("@@GAME@@") == 1, "invalid template")
    data = json.dumps(game, separators=(",", ":")).replace("<", r"\u003c")
    content = template.replace("@@GAME@@", data).encode()
    report = dict(format="tideway-build/1", brief_sha256=sha256(raw).hexdigest(),
                  html_sha256=sha256(content).hexdigest(), bytes=len(content),
                  unique_stages=len(game["stages"]), browser="not_assessed")
    output.mkdir(parents=True, exist_ok=False)
    (output / "index.html").write_bytes(content)
    (output / "brief.json").write_bytes(raw)
    (output / "build.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory")
    parser.add_argument("--brief", type=Path, default=ROOT / "examples/tideway.json")
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.brief, args.output)))
    except (ValueError, OSError, RecursionError) as error:
        sys.exit(f"Build blocked: {error}")
