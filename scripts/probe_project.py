#!/usr/bin/env python3
"""Read-only, conservative engine marker probe for a game project directory."""
import argparse
import json
import re
from pathlib import Path

FORMAT = "gamedev-project-probe/1"


def _read_text(path):
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""


def probe(root):
    root = Path(root).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"project root is not an existing directory: {root}")

    markers = []
    version = None
    version_status = "not_available"
    version_source = None
    notes = []

    godot_file = root / "project.godot"
    if godot_file.is_file():
        markers.append({"engine": "godot", "path": "project.godot"})
        project_text = _read_text(godot_file)
        feature_match = re.search(r'^config/features\s*=\s*PackedStringArray\((.*?)\)', project_text, re.M)
        if feature_match:
            hints = re.findall(r'"([^"\\]*(?:\\.[^"\\]*)*)"', feature_match.group(1))
            version_status = "compatibility_hint_only"
            notes.append({"kind": "godot_feature_hints", "values": hints, "meaning": "Compatibility hints only; not the exact editor version."})
        else:
            notes.append({"kind": "version_unknown", "message": "project.godot does not identify the exact editor version."})

    unity_version_file = root / "ProjectSettings" / "ProjectVersion.txt"
    if unity_version_file.is_file():
        markers.append({"engine": "unity", "path": "ProjectSettings/ProjectVersion.txt"})
        text = _read_text(unity_version_file)
        match = re.search(r'^m_EditorVersion:\s*(\S+)\s*$', text, re.M)
        if match:
            version = match.group(1)
            version_status = "project_pinned"
            version_source = "ProjectSettings/ProjectVersion.txt"
        else:
            notes.append({"kind": "version_unreadable", "message": "Unity ProjectVersion.txt has no m_EditorVersion value."})

    unreal_files = sorted(root.glob("*.uproject"))
    for project_file in unreal_files:
        markers.append({"engine": "unreal", "path": project_file.name})
        try:
            descriptor = json.loads(_read_text(project_file))
        except json.JSONDecodeError:
            descriptor = None
        if isinstance(descriptor, dict) and descriptor.get("EngineAssociation") is not None:
            notes.append({"kind": "unreal_engine_association", "value": descriptor["EngineAssociation"], "meaning": "Association identifier only; not assumed to be an exact semantic engine version."})
            if len(unreal_files) == 1:
                version_status = "association_only"
                version_source = project_file.name

    engines = sorted({item["engine"] for item in markers})
    if not markers:
        status = "UNKNOWN"
        engine = None
        notes.append({"kind": "no_project_marker", "message": "No supported engine project marker was found at the selected root."})
    elif len(engines) > 1 or len(unreal_files) > 1:
        status = "CONFLICT"
        engine = None
        version = None
        version_status = "conflict"
        version_source = None
        notes.append({"kind": "multiple_project_markers", "message": "Multiple engine types or Unreal project descriptors exist at this root; select the intended project root explicitly."})
    else:
        status = "FOUND"
        engine = engines[0]

    return {
        "format": FORMAT,
        "root": str(root),
        "status": status,
        "engine": engine,
        "markers": markers,
        "version": version,
        "version_status": version_status,
        "version_source": version_source,
        "notes": notes,
        "mutated_files": False,
        "scope": "filesystem marker probe only; does not execute an engine or verify runtime compatibility"
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_root", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(probe(args.project_root), ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"result": "INVALID", "reason": str(exc)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
