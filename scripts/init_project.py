#!/usr/bin/env python3
"""Safely preview or create a .gamedev-forge/project.json state file."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re

if __package__:
    from .validate_project_state import validate
else:
    from validate_project_state import validate

ID = re.compile(r"^[a-z][a-z0-9-]{0,63}$")
GATES = ("intake", "project-audit", "architecture", "visual-audio-bible",
         "golden-samples", "playable-slice", "pipeline-lock", "content-scale", "release")


def initialize(root, project_id, name, repository=None, design_format="none",
               design_revision=None, manifest_path=None, manifest_sha256=None,
               unit_ids=None, platforms=None, apply=False, now=None):
    root = Path(root).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"project root does not exist or is not a directory: {root}")
    if not isinstance(project_id, str) or not ID.fullmatch(project_id):
        raise ValueError("project_id must be a lowercase stable ID")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("project name is required")
    unit_ids = list(unit_ids or [])
    platforms = list(platforms or [])
    stamp = now or datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    if design_format == "gdd-handoff/1":
        authority = "GDD-Forge"
    elif design_format == "user-spec/1":
        authority = "user-approved-spec"
    elif design_format == "none":
        authority = "none"
    else:
        raise ValueError("unsupported design format")
    state = {
        "format": "gamedev-project-state/1",
        "project": {"id": project_id, "name": name.strip(), "repository": repository, "baseline_commit": None},
        "design": {"authority": authority, "format": design_format, "revision": design_revision,
                   "manifest_path": manifest_path, "manifest_sha256": manifest_sha256, "unit_ids": unit_ids},
        "engine": {"status": "undecided", "name": None, "version": None},
        "platforms": platforms,
        "current_stage": "intake",
        "gates": [{"id": gate_id, "status": "pending", "evidence_refs": [], "blockers": [],
                   "decision_by": None, "reason": None} for gate_id in GATES],
        "production": {"visual_bible_path": None, "audio_bible_path": None, "style_contract_path": None,
                       "art_manifest_path": None, "audio_manifest_path": None},
        "work": {"active_task_ids": [], "blocked_task_ids": [], "completed_task_ids": []},
        "references": {"decisions_path": ".gamedev-forge/decisions.jsonl",
                       "evidence_root": ".gamedev-forge/evidence",
                       "project_lessons_path": ".gamedev-forge/lessons.jsonl"},
        "learning": {"scope": "project_only", "shared_write_policy": "proposal_only"},
        "created_at": stamp, "updated_at": stamp,
    }
    validate(state)
    target_dir = root / ".gamedev-forge"
    target_file = target_dir / "project.json"
    if target_dir.exists():
        raise FileExistsError(f"refusing to overwrite existing project state directory: {target_dir}")
    if apply:
        target_dir.mkdir()
        target_file.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"state": state, "path": target_file, "written": bool(apply)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--project-id", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--repository")
    parser.add_argument("--design-format", choices=("none","user-spec/1","gdd-handoff/1"), default="none")
    parser.add_argument("--design-revision")
    parser.add_argument("--manifest-path")
    parser.add_argument("--manifest-sha256")
    parser.add_argument("--unit-id", action="append", default=[])
    parser.add_argument("--platform", action="append", default=[])
    parser.add_argument("--apply", action="store_true", help="write state; without this flag only print a dry-run preview")
    args = parser.parse_args()
    try:
        result = initialize(args.root, args.project_id, args.name, args.repository,
                            args.design_format, args.design_revision, args.manifest_path,
                            args.manifest_sha256, args.unit_id, args.platform, args.apply)
        print(json.dumps({"result":"PASS","written":result["written"],
                          "path":str(result["path"]),"state":result["state"]}, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, TypeError) as error:
        print(json.dumps({"result":"INVALID","reason":str(error)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
