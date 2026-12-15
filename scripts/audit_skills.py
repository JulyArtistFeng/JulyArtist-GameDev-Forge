"""Audit JulyArtist-GameDev-Forge Skill metadata, routing paths and basic scope contracts."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def parse_skill(path, root):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path.relative_to(root)}: missing frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"{path.relative_to(root)}: unclosed frontmatter") from exc
    front = "\n".join(lines[1:end])
    name = re.search(r"^name:\s*(\S+)\s*$", front, re.M)
    description = re.search(r"^description:\s*(.+)$", front, re.M)
    if not name or not description or not description.group(1).strip():
        raise ValueError(f"{path.relative_to(root)}: name/description required")
    return text, name.group(1), description.group(1)


def audit(root=ROOT):
    root = Path(root).resolve()
    paths = [root / "SKILL.md"] + sorted((root / "skills").glob("*/SKILL.md"))
    if not paths[0].is_file():
        raise ValueError("root SKILL.md missing")
    names = {}
    parsed = {}
    for path in paths:
        if not path.is_file():
            raise ValueError(f"missing Skill file: {path}")
        text, name, description = parse_skill(path, root)
        if name in names:
            raise ValueError(f"duplicate Skill name: {name}")
        names[name] = path
        parsed[path] = (text, name, description)
        metadata_path = (root / "agents/openai.yaml") if path == paths[0] else (path.parent / "agents/openai.yaml")
        if not metadata_path.is_file():
            raise ValueError(f"missing Codex UI metadata: {metadata_path.relative_to(root)}")
        metadata = metadata_path.read_text(encoding="utf-8")
        for field in ("display_name", "short_description", "default_prompt"):
            if not re.search(rf"^  {field}:\s*\S", metadata, re.M):
                raise ValueError(f"{name}: missing metadata field {field}")
        if f"${name}" not in metadata:
            raise ValueError(f"{name}: default prompt must reference its Skill id")
        if path != paths[0]:
            if path.parent.name != name:
                raise ValueError(f"directory/name mismatch: {path.parent.name} != {name}")
            if "not" not in description.lower():
                raise ValueError(f"{name}: description must declare a non-trigger")
            if "## Procedure" not in text and "## Required inputs" not in text:
                raise ValueError(f"{name}: missing executable procedure/input section")
    root_text = parsed[paths[0]][0]
    if "gdd-handoff/1" not in root_text or "GDD-Forge" not in root_text:
        raise ValueError("root Skill must preserve the GDD-Forge handoff boundary")
    if "## Agent policy" not in root_text:
        raise ValueError("root Skill must state the Skills-first agent policy")
    if re.search(r"\bGodot\s*4|\bUnity\s*\d|\bUnreal\s*\d", root_text, re.I):
        raise ValueError("root Skill must not lock a specific engine/version")
    refs = re.findall(r"`(skills/[a-z0-9-]+/SKILL\.md)`", root_text)
    if not refs:
        raise ValueError("root Skill has no routed child Skills")
    for ref in refs:
        target = root / ref
        if not target.is_file():
            raise ValueError(f"broken Skill route: {ref}")
    if len(set(refs)) != len(refs):
        raise ValueError("duplicate Skill route")
    if set(refs) != {p.relative_to(root).as_posix() for p in paths[1:]}:
        raise ValueError("root router and installed Skill set differ")
    return {"result": "PASS", "skills": len(paths), "names": [parsed[p][1] for p in paths], "routes": len(refs), "codex_metadata": len(paths)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.root), ensure_ascii=False))
        return 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"result": "INVALID", "reason": str(exc)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
