"""Create an offline Lumenfall review or validate a returned assessment."""
import argparse
from base64 import b64encode
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import wave
from zipfile import ZipFile, BadZipFile

if __package__:
    from .verify_task_evidence import file_at, read_json, verify
    from .visual_targets import describe, insist
else:
    from verify_task_evidence import file_at, read_json, verify
    from visual_targets import describe, insist

PROFILES = {"desktop": "桌面", "mobile": "移动模拟"}
STATES = {"intro": "开场", "playing": "游玩", "paused": "暂停", "won": "通关", "restart": "重新开始"}
ASSETS = {"game.js", "index.html", "styles.css"}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inspect(root):
    def source(name):
        return file_at(root, name)

    capture = source("capture.json")
    data = read_json(capture.read_bytes())
    build = source("lumenfall.zip")
    ledger = read_json(source("ledger.json").read_bytes())
    actual = verify(source("task.json").read_bytes(), root, data["commit"], digest(build))
    insist(actual == ledger and actual["result"] == "PASS" and
           data["build_sha256"] == digest(build), "stale or blocked ledger")
    with ZipFile(build) as archive:
        insist(sorted(archive.namelist()) == sorted(ASSETS), "unexpected build contents")
        insist(all(info.file_size <= 8_000_000 for info in archive.infolist()), "oversized game file")
        insist({k: sha256(archive.read(k)).hexdigest() for k in ASSETS} == data["assets"],
               "served files differ from archive")
    items = {}
    seen = set()
    for profile, label in PROFILES.items():
        sample = data[profile]
        insist(set(sample["states"]) == set(STATES), "incomplete states")
        view = sample["viewport"]
        for key, title in STATES.items():
            row = sample["states"][key]
            name = f"{profile}-{key}.png"
            insist(row["file"] == name, "unexpected screenshot path")
            image = source(name)
            desc = describe(image)
            insist(desc["sha256"] == row["sha256"] and row["sha256"] not in seen, "changed or reused frame")
            seen.add(row["sha256"])
            insist(desc["pixels"] == [view["width"], view["height"]], "wrong viewport")
            state = row["state"]
            insist(state["mode"] == ("playing" if key == "restart" else key), "wrong state")
            insist(state["shardsCollected"] == (3 if key == "won" else 0)
                   and state["beaconActive"] is (key == "won"), "wrong progress")
            items[name] = (label + " · " + title, image)
        sound = source(profile + ".wav")
        insist(digest(sound) == sample["wav"], "changed audio")
        with wave.open(str(sound), "rb") as audio:
            insist(audio.getnchannels() == 1 and audio.getsampwidth() == 2
                   and audio.getframerate() == sample["rate"] and audio.getnframes() == 32768,
                   "unexpected sample format")
            raw = audio.readframes(32768)
            insist(len(raw) == 65536 and any(raw), "empty or truncated audio")
        items[sound.name] = (label + " · 主音轨采样", sound)
    binding = dict(commit=data["commit"], build_sha256=digest(build), capture_sha256=digest(capture))
    return binding, items


def assess(binding, items, response):
    insist(response["format"] == "lumenfall-review/1" and response["binding"] == binding,
           "review belongs to another run")
    reviewer = response["reviewer"]
    insist(isinstance(reviewer, str) and reviewer.strip(), "missing reviewer")
    rows = response["items"]
    insist(isinstance(rows, dict) and set(rows) == set(items), "missing or extra findings")
    issues = []
    for name, row in rows.items():
        insist(row["result"] in ("accept", "revise", "unassessed"), "invalid verdict")
        insist(isinstance(row["note"], str) and len(row["note"].strip()) >= 4, "missing finding")
        if row["result"] != "accept":
            issues.append(name)
    return dict(result="BLOCKED" if issues else "REPORTED_ACCEPTANCE", unresolved=issues,
                reviewer=reviewer, binding=binding, scope="reported findings only")


def page(binding, items):
    parts = []
    for key, (title, path) in items.items():
        data = b64encode(path.read_bytes()).decode("ascii")
        media = (f'<audio controls src="data:audio/wav;base64,{data}"></audio>' if key.endswith(".wav")
                 else f'<img alt="{escape(title)}" src="data:image/png;base64,{data}">')
        parts.append(f'<article data-id="{key}"><h2>{escape(title)}</h2>{media}'
                     '<select required aria-label="评价"><option value="">待审核</option>'
                     '<option value="accept">通过</option><option value="revise">需要修改</option>'
                     '<option value="unassessed">无法判断</option></select>'
                     '<textarea required minlength="4" placeholder="记录具体观察或修改意见，至少四个字"></textarea></article>')
    template = Path(__file__).with_name("review_packet.html").read_text(encoding="utf-8")
    return template.replace("@@BINDING@@", escape(json.dumps(binding), quote=True)).replace("@@CARDS@@", "".join(parts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--review", type=Path)
    args = parser.parse_args()
    try:
        binding, items = inspect(args.root)
        if args.review:
            report = assess(binding, items, read_json(args.review.read_bytes()))
            print(json.dumps(report, ensure_ascii=False))
            return 0 if not report["unresolved"] else 1
        html = page(binding, items)
        with (args.root / "review.html").open("x", encoding="utf-8") as stream:
            stream.write(html)
        print("Review packet ready", len(items), "items, human findings pending", binding)
        return 0
    except (OSError, ValueError, KeyError, TypeError, EOFError, wave.Error, BadZipFile) as error:
        parser.exit(2, str(error) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())
