import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.audit_skills import audit

ROOT = Path(__file__).resolve().parents[1]


class SkillAuditTests(unittest.TestCase):
    def test_current_skill_set_routes(self):
        result = audit(ROOT)
        self.assertEqual(result["result"], "PASS")
        # Derive counts from the audited inventory so adding a legitimate Skill
        # does not create a stale-count failure in every CI matrix job.
        self.assertEqual(result["skills"], len(result["names"]))
        self.assertEqual(result["routes"], result["skills"] - 1)
        self.assertEqual(result["codex_metadata"], result["skills"])

    def test_audit_accepts_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            shutil.copytree(ROOT, directory, dirs_exist_ok=True)
            self.assertEqual(audit(directory)["result"], "PASS")

    def test_missing_metadata_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            shutil.copytree(ROOT, directory, dirs_exist_ok=True)
            (Path(directory) / "skills/implementation/agents/openai.yaml").unlink()
            with self.assertRaises(ValueError):
                audit(directory)

    def test_missing_skill_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            shutil.copytree(ROOT, directory, dirs_exist_ok=True)
            (Path(directory) / "skills/build-release/SKILL.md").unlink()
            with self.assertRaises(ValueError):
                audit(directory)

    def test_duplicate_name_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            shutil.copytree(ROOT, directory, dirs_exist_ok=True)
            path = Path(directory) / "skills/build-release/SKILL.md"
            path.write_text(path.read_text().replace("name: build-release", "name: performance", 1))
            with self.assertRaises(ValueError):
                audit(directory)

    def test_engine_lock_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            shutil.copytree(ROOT, directory, dirs_exist_ok=True)
            path = Path(directory) / "SKILL.md"
            path.write_text(path.read_text() + "\nUse Godot 4 only.\n")
            with self.assertRaises(ValueError):
                audit(directory)


if __name__ == "__main__":
    unittest.main()
