"""Import and replay a trusted Godot project from an isolated Git snapshot."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def snapshot(project, work):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(project), *args], timeout=60)

    commit = git("rev-parse", "--verify", "HEAD").decode().strip()
    tree = git("rev-parse", commit + ":./").decode().strip()
    records = git("ls-tree", "--full-tree", "-rz", tree).split(b"\0")
    for record in filter(None, records):
        metadata, raw = record.split(b"\t", 1)
        mode, kind, oid = metadata.decode().split()
        name = raw.decode()
        if kind != "blob" or mode not in ("100644", "100755") or ":" in name or "\\" in name:
            raise ValueError(f"unsupported project entry: {name}")
        if any(p in ("", ".", "..", ".git", ".godot") for p in name.split("/")):
            raise ValueError(f"unsafe or cached entry: {name}")
        dest = work / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as output:
            subprocess.run(["git", "-C", str(project), "cat-file", "blob", oid],
                           stdout=output, check=True, timeout=60)
        if mode == "100755":
            dest.chmod(0o755)
    for name in ("project.godot", "export_presets.cfg"):
        if not (work / name).is_file():
            raise ValueError(f"missing tracked {name}")
    return commit, tree


def check(project, output, editor, version, preset, marker, timeout=180):
    binary = shutil.which(str(editor))
    if not binary or not marker.strip() or not preset.strip() or timeout < 1:
        raise ValueError("need an installed editor, preset, marker and positive timeout")
    binary = str(Path(binary).resolve())
    output = output.resolve()
    project = project.resolve(strict=True)
    if output.is_relative_to(project):
        raise ValueError("choose an output directory outside the source project")
    output.mkdir(parents=True, exist_ok=False)
    report = dict(format="godot-pack-check/1", result="BLOCKED", stages=[], preset=preset,
                  marker=marker, editor_sha256=sha(Path(binary)))
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        work = tmp / "source"
        replay = tmp / "replay"
        work.mkdir()
        replay.mkdir()
        env = dict(os.environ)
        for key in ("HOME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME", "APPDATA", "LOCALAPPDATA"):
            env[key] = str(tmp / "profile" / key)
            Path(env[key]).mkdir(parents=True)

        def run(stage, cwd, args, expected=None):
            log = output / (stage + ".log")
            with log.open("xb") as stream:
                proc = subprocess.run([binary, *args], cwd=cwd, env=env, timeout=timeout,
                                      stdout=stream, stderr=subprocess.STDOUT)
            text = log.read_text(encoding="utf-8", errors="replace")
            report["stages"].append(dict(name=stage, status=proc.returncode, sha256=sha(log)))
            if proc.returncode or "ERROR:" in text or (expected and expected not in text.splitlines()):
                raise ValueError(f"{stage} failed, inspect {log.name}")
            return text.strip()

        try:
            report["version"] = run("version", tmp, ["--version"])
            if report["version"] != version:
                raise ValueError("editor version mismatch")
            report["commit"], report["tree"] = snapshot(project, work)
            run("import", work, ["--headless", "--import"])
            run("startup", work, ["--headless", "--quit-after", "300"], marker)
            pack = replay / "game.pck"
            run("export", work, ["--headless", "--export-pack", preset, str(pack)])
            if not pack.is_file() or not pack.stat().st_size or pack.is_symlink():
                raise ValueError("missing or unsafe pack")
            report["pack_sha256"] = sha(pack)
            shutil.rmtree(work)
            run("replay", replay, ["--headless", "--main-pack", str(pack), "--quit-after", "300"], marker)
            if report["pack_sha256"] != sha(pack):
                raise ValueError("pack changed during replay")
            shutil.copyfile(pack, output / "game.pck")
            report["result"] = "PASS"
        finally:
            (output / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--editor", default="godot")
    for key in ("version", "preset", "marker"):
        parser.add_argument("--" + key, required=True)
    parser.add_argument("--timeout", type=int, default=180)
    try:
        print(json.dumps(check(**vars(parser.parse_args()))))
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(2, str(error) + "\n")
