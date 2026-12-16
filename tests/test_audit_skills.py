import tempfile, unittest, shutil
from pathlib import Path
from scripts.audit_skills import audit
ROOT=Path(__file__).resolve().parents[1]
class SkillAuditTests(unittest.TestCase):
 def test_current_skill_set_routes(self):
  r=audit(ROOT); self.assertEqual(r["result"],"PASS"); self.assertEqual(r["skills"],18); self.assertEqual(r["routes"],17); self.assertEqual(r["codex_metadata"],18)
 def test_audit_accepts_copy(self):
  with tempfile.TemporaryDirectory() as d:
   shutil.copytree(ROOT,d,dirs_exist_ok=True); self.assertEqual(audit(d)["result"],"PASS")
 def test_missing_metadata_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   shutil.copytree(ROOT,d,dirs_exist_ok=True); (Path(d)/"skills/implementation/agents/openai.yaml").unlink()
   with self.assertRaises(ValueError): audit(d)
 def test_missing_skill_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   shutil.copytree(ROOT,d,dirs_exist_ok=True); (Path(d)/"skills/build-release/SKILL.md").unlink()
   with self.assertRaises(ValueError): audit(d)
 def test_duplicate_name_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   shutil.copytree(ROOT,d,dirs_exist_ok=True); p=Path(d)/"skills/build-release/SKILL.md"; p.write_text(p.read_text().replace("name: build-release","name: performance",1))
   with self.assertRaises(ValueError): audit(d)
 def test_engine_lock_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   shutil.copytree(ROOT,d,dirs_exist_ok=True); p=Path(d)/"SKILL.md"; p.write_text(p.read_text()+"\nUse Godot 4 only.\n")
   with self.assertRaises(ValueError): audit(d)
if __name__=="__main__": unittest.main()
