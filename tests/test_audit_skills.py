import tempfile
import unittest
from pathlib import Path
from scripts.audit_skills import audit

ROOT=Path(__file__).resolve().parents[1]

class SkillAuditTests(unittest.TestCase):
    def test_current_skill_set_routes(self):
        result=audit(ROOT)
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(result["skills"], 8)
        self.assertEqual(result["routes"], 7)
        self.assertEqual(result["codex_metadata"], 8)

    def test_audit_accepts_an_independent_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            import shutil
            shutil.copytree(ROOT, target, dirs_exist_ok=True)
            self.assertEqual(audit(target)["result"], "PASS")

    def test_missing_codex_metadata_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            import shutil
            shutil.copytree(ROOT, target, dirs_exist_ok=True)
            (target/"skills/implementation/agents/openai.yaml").unlink()
            with self.assertRaises(ValueError): audit(target)

    def test_missing_routed_skill_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            import shutil
            shutil.copytree(ROOT, target, dirs_exist_ok=True)
            (target/"skills/build-release/SKILL.md").unlink()
            with self.assertRaises(ValueError): audit(target)

    def test_duplicate_skill_name_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            import shutil
            shutil.copytree(ROOT, target, dirs_exist_ok=True)
            p=target/"skills/build-release/SKILL.md"
            p.write_text(p.read_text().replace("name: build-release", "name: performance", 1))
            with self.assertRaises(ValueError): audit(target)

    def test_engine_lock_in_root_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            import shutil
            shutil.copytree(ROOT, target, dirs_exist_ok=True)
            p=target/"SKILL.md"
            p.write_text(p.read_text()+"\nUse Godot 4 only.\n")
            with self.assertRaises(ValueError): audit(target)

if __name__ == "__main__":
    unittest.main()
