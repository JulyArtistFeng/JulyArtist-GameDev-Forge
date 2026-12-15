"""Audit optional engine adapter manifests and honest validation status."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {"format", "id", "display_name", "project_markers", "version_policy", "capabilities", "runtime_verified", "validation_status", "official_references"}
VALID_STATUSES = {"documented_not_runtime_verified", "runtime_verified"}


def audit(root=ROOT):
    root = Path(root).resolve()
    adapters = root / "adapters"
    results = []
    for directory in sorted(p for p in adapters.iterdir() if p.is_dir()):
        if directory.name.startswith("_"):
            continue
        manifest_path = directory / "adapter.json"
        guide_path = directory / "ADAPTER.md"
        if not manifest_path.is_file() or not guide_path.is_file():
            raise ValueError(f"{directory.name}: adapter.json and ADAPTER.md are required")
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        if type(data) is not dict or set(data) != REQUIRED:
            raise ValueError(f"{directory.name}: invalid adapter manifest fields")
        if data["format"] != "gamedev-engine-adapter/1" or data["id"] != directory.name:
            raise ValueError(f"{directory.name}: invalid adapter format/id")
        if not isinstance(data["display_name"], str) or not data["display_name"].strip():
            raise ValueError(f"{directory.name}: display_name required")
        if type(data["project_markers"]) is not list or not data["project_markers"] or not all(type(x) is str and x.strip() for x in data["project_markers"]):
            raise ValueError(f"{directory.name}: project_markers required")
        if type(data["version_policy"]) is not str or not data["version_policy"].strip():
            raise ValueError(f"{directory.name}: version_policy required")
        if type(data["capabilities"]) is not dict or not data["capabilities"]:
            raise ValueError(f"{directory.name}: capabilities required")
        if type(data["runtime_verified"]) is not bool or data["validation_status"] not in VALID_STATUSES:
            raise ValueError(f"{directory.name}: invalid validation status")
        if data["runtime_verified"] != (data["validation_status"] == "runtime_verified"):
            raise ValueError(f"{directory.name}: runtime_verified/status mismatch")
        refs = data["official_references"]
        if type(refs) is not list or not refs or not all(type(x) is str and x.startswith("https://") for x in refs):
            raise ValueError(f"{directory.name}: official HTTPS references required")
        guide = guide_path.read_text(encoding="utf-8")
        for heading in ("## Trigger and non-triggers", "## Required inputs", "## Detection and baseline", "## Safe command patterns", "## Verification sequence", "## Negative tests and fail-closed behavior", "## Evidence record", "## Official references"):
            if heading not in guide:
                raise ValueError(f"{directory.name}: missing section {heading}")
        if data["validation_status"] == "documented_not_runtime_verified" and "not runtime-verified" not in guide.lower():
            raise ValueError(f"{directory.name}: guide must disclose lack of runtime verification")
        results.append({"id": data["id"], "status": data["validation_status"], "runtime_verified": data["runtime_verified"]})
    return {"result": "PASS", "adapters": len(results), "items": results, "scope": "manifest and documentation structure only; does not execute an engine"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.root), ensure_ascii=False))
        return 0
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        print(json.dumps({"result": "INVALID", "reason": str(exc)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
