"""Validate engine-neutral game art/audio manifests and optional source-file hashes."""
import argparse
import hashlib
import json
import re
from pathlib import Path, PurePosixPath, PureWindowsPath

HASH = re.compile(r"^[a-f0-9]{64}$")
ASSET_KEY = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}$")
STATES = {"draft", "candidate", "approved", "deprecated"}
RIGHTS = {"original_work", "licensed", "public_domain", "review_required", "restricted"}
REVIEWS = {"not_assessed", "pass", "fail"}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def common(asset, label):
    need(isinstance(asset, dict), f"{label}: asset must be an object")
    required = (
        "id", "path", "sha256", "source", "license", "placeholder",
        "production_state", "ai_disclosure",
    )
    for key in required:
        need(key in asset, f"{label}: missing {key}")

    need(
        isinstance(asset["id"], str)
        and re.fullmatch(r"[a-z][a-z0-9-]{0,63}", asset["id"]),
        f"{label}: invalid id",
    )

    path = asset["path"]
    need(
        isinstance(path, str)
        and path
        and path == path.strip()
        and "\\" not in path
        and "\x00" not in path
        and not any(ord(char) < 32 for char in path),
        f"{label}: invalid path",
    )
    posix_path = PurePosixPath(path)
    windows_path = PureWindowsPath(path)
    need(
        not posix_path.is_absolute()
        and not windows_path.is_absolute()
        and not windows_path.drive
        and ".." not in posix_path.parts
        and path == posix_path.as_posix()
        and ":" not in path,
        f"{label}: path must be a normalized relative path",
    )

    asset_key = asset.get("asset_key")
    need(
        asset_key is None
        or (isinstance(asset_key, str) and ASSET_KEY.fullmatch(asset_key)),
        f"{label}: invalid asset_key",
    )
    need(
        asset["sha256"] is None
        or (isinstance(asset["sha256"], str) and HASH.fullmatch(asset["sha256"])),
        f"{label}: invalid sha256",
    )
    need(type(asset["placeholder"]) is bool, f"{label}: placeholder must be boolean")
    need(asset["production_state"] in STATES, f"{label}: invalid production_state")
    need(
        asset["ai_disclosure"] in {"not_applicable", "review_required", "disclosed"},
        f"{label}: invalid ai_disclosure",
    )

    source = asset["source"]
    need(
        isinstance(source, dict)
        and source.get("kind") in {"generated", "authored", "licensed", "procedural"}
        and type(source.get("ai_generated")) is bool,
        f"{label}: invalid source",
    )
    if source["kind"] == "generated":
        need(
            bool(source.get("tool")) and source["ai_generated"],
            f"{label}: generated source requires tool and AI flag",
        )

    license_info = asset["license"]
    need(
        isinstance(license_info, dict)
        and license_info.get("status") in RIGHTS
        and isinstance(license_info.get("basis"), str)
        and license_info["basis"].strip(),
        f"{label}: invalid license",
    )
    if license_info["status"] == "licensed":
        need(
            bool(license_info.get("source_url") or license_info.get("attribution")),
            f"{label}: licensed asset needs source URL or attribution",
        )


def approved(asset, label, review_fields):
    if asset["production_state"] != "approved":
        return
    need(not asset["placeholder"], f"{label}: placeholder cannot be approved")
    need(
        isinstance(asset["sha256"], str) and HASH.fullmatch(asset["sha256"]),
        f"{label}: approved asset needs sha256",
    )
    need(
        asset["license"]["status"] in {"original_work", "licensed", "public_domain"},
        f"{label}: rights unresolved",
    )
    need(
        asset["ai_disclosure"] in {"not_applicable", "disclosed"},
        f"{label}: AI disclosure incomplete",
    )
    if asset["source"]["ai_generated"]:
        need(
            asset["ai_disclosure"] == "disclosed",
            f"{label}: AI-generated approved asset must be disclosed",
        )
    for field in review_fields:
        need(asset[field] == "pass", f"{label}: {field} must pass")


def validate(data, manifest=None, check_files=False):
    need(isinstance(data, dict), "manifest must be an object")
    manifest_format = data.get("format")
    need(
        manifest_format in {"game-art-manifest/1", "game-audio-manifest/1"},
        "unsupported manifest format",
    )
    need(
        bool(data.get("project_id")) and bool(data.get("design_revision")),
        "project_id and design_revision required",
    )
    assets = data.get("assets")
    need(isinstance(assets, list) and assets, "assets must be a non-empty array")

    ids = set()
    identities = set()
    paths = {}
    for index, asset in enumerate(assets):
        label = f"assets[{index}]"
        common(asset, label)

        need(asset["id"] not in ids, f"{label}: duplicate id")
        ids.add(asset["id"])

        asset_key = asset.get("asset_key")
        identity = (asset["path"], asset_key or "")
        need(identity not in identities, f"{label}: duplicate path/asset_key")
        identities.add(identity)
        paths.setdefault(asset["path"], []).append(asset_key)

        if manifest_format == "game-art-manifest/1":
            need(
                asset.get("category") in {
                    "character", "creature", "environment", "tile", "portrait",
                    "ui", "icon", "effect", "texture", "font", "other",
                },
                f"{label}: invalid category",
            )
            dimensions = asset.get("dimensions_px")
            pivot = asset.get("pivot")
            need(
                isinstance(dimensions, list)
                and len(dimensions) == 2
                and all(type(value) is int and value > 0 for value in dimensions),
                f"{label}: invalid dimensions",
            )
            need(
                type(asset.get("frames")) is int and asset["frames"] > 0,
                f"{label}: invalid frames",
            )
            need(
                isinstance(pivot, list)
                and len(pivot) == 2
                and all(
                    isinstance(value, (int, float)) and 0 <= value <= 1
                    for value in pivot
                ),
                f"{label}: invalid pivot",
            )
            need(
                asset.get("visual_review") in REVIEWS,
                f"{label}: invalid visual_review",
            )
            approved(asset, label, ("visual_review",))
        else:
            need(
                asset.get("category") in {"music", "sfx", "ambience", "voice", "ui"},
                f"{label}: invalid category",
            )
            need(
                type(asset.get("duration_ms")) is int and asset["duration_ms"] > 0,
                f"{label}: invalid duration",
            )
            need(
                type(asset.get("sample_rate_hz")) is int and asset["sample_rate_hz"] >= 8000,
                f"{label}: invalid sample rate",
            )
            need(
                type(asset.get("channels")) is int and 1 <= asset["channels"] <= 8,
                f"{label}: invalid channels",
            )
            need(
                type(asset.get("loop")) is bool and bool(asset.get("bus")),
                f"{label}: loop and bus required",
            )
            need(
                asset.get("playback_review") in REVIEWS
                and asset.get("mix_review") in REVIEWS,
                f"{label}: invalid audio review",
            )
            approved(asset, label, ("playback_review", "mix_review"))

        if check_files:
            need(
                manifest is not None
                and isinstance(asset["sha256"], str)
                and HASH.fullmatch(asset["sha256"]),
                f"{label}: --check-files needs manifest path and sha256",
            )
            root = manifest.parent.resolve()
            target = root.joinpath(*PurePosixPath(asset["path"]).parts)
            resolved_target = target.resolve()
            try:
                resolved_target.relative_to(root)
            except ValueError as error:
                raise ValueError(
                    f"{label}: source path resolves outside manifest directory"
                ) from error
            need(target.is_file(), f"{label}: missing file {asset['path']}")
            need(
                hashlib.sha256(target.read_bytes()).hexdigest() == asset["sha256"],
                f"{label}: hash mismatch",
            )

    for path, asset_keys in paths.items():
        if len(asset_keys) > 1:
            need(
                all(asset_keys) and len(asset_keys) == len(set(asset_keys)),
                f"multiple assets share {path}; each needs a unique asset_key",
            )

    return {
        "result": "PASS",
        "format": manifest_format,
        "assets": len(assets),
        "file_hashes_checked": check_files,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--check-files", action="store_true")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        print(json.dumps(
            validate(data, args.manifest.resolve(), args.check_files),
            ensure_ascii=False,
        ))
        return 0
    except (OSError, ValueError, TypeError, RuntimeError) as error:
        print(json.dumps({"result": "INVALID", "reason": str(error)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
