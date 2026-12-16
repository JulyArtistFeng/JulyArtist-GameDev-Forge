import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.audit_project_baseline import audit


GIT_AVAILABLE = shutil.which("git") is not None


def git(root, *args):
    return subprocess.run(
        ["git", "-C", str(root), *args],
        check=True, capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )


def init_repo(root):
    root.mkdir(parents=True, exist_ok=True)
    git(root, "init")
    git(root, "config", "user.name", "GameDev Forge Tests")
    git(root, "config", "user.email", "gamedev-forge-tests@example.invalid")
    (root / "README.md").write_text("baseline\n", encoding="utf-8")
    git(root, "add", "README.md")
    git(root, "commit", "-m", "initial baseline")
    git(root, "branch", "-M", "main")


@unittest.skipUnless(GIT_AVAILABLE, "Git is required for baseline safety tests")
class ProjectBaselineAuditTests(unittest.TestCase):
    def test_clean_default_branch_allows_only_isolated_worktree_creation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "project"
            init_repo(root)
            result = audit(root, now="2026-12-17T00:00:00Z")
        self.assertEqual(result["format"], "gamedev-project-baseline/1")
        self.assertEqual(result["git"]["status"], "FOUND")
        self.assertEqual(result["git"]["branch"], "main")
        self.assertFalse(result["git"]["dirty"])
        self.assertTrue(result["safety"]["can_create_worktree"])
        self.assertFalse(result["safety"]["can_edit_in_place"])
        self.assertEqual(result["safety"]["verdict"], "SAFE_TO_CREATE_WORKTREE")
        self.assertFalse(result["mutated_files"])

    def test_dirty_staged_unstaged_and_untracked_changes_block_worktree_creation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "project"
            init_repo(root)
            (root / "staged.txt").write_text("staged\n", encoding="utf-8")
            git(root, "add", "staged.txt")
            (root / "README.md").write_text("modified\n", encoding="utf-8")
            (root / "untracked.txt").write_text("untracked\n", encoding="utf-8")
            result = audit(root)
        self.assertTrue(result["git"]["dirty"])
        self.assertGreaterEqual(result["git"]["counts"]["staged"], 1)
        self.assertGreaterEqual(result["git"]["counts"]["unstaged"], 1)
        self.assertGreaterEqual(result["git"]["counts"]["untracked"], 1)
        self.assertFalse(result["safety"]["can_create_worktree"])
        self.assertEqual(result["safety"]["verdict"], "BLOCKED_DIRTY_WORKTREE")

    def test_in_progress_rebase_blocks_worktree_creation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "project"
            init_repo(root)
            marker = Path(git(root, "rev-parse", "--git-path", "rebase-merge").stdout.strip())
            if not marker.is_absolute():
                marker = root / marker
            marker.mkdir(parents=True)
            result = audit(root)
        self.assertIn("rebase_merge", result["git"]["operations"])
        self.assertFalse(result["safety"]["can_create_worktree"])
        self.assertEqual(result["safety"]["verdict"], "BLOCKED_OPERATION_IN_PROGRESS")

    def test_worktree_inventory_reports_existing_isolated_worktrees(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "project"
            secondary = Path(temp) / "task-worktree"
            init_repo(root)
            git(root, "worktree", "add", "-b", "task/example", str(secondary), "HEAD")
            result = audit(root)
        self.assertEqual(result["git"]["worktrees_status"], "FOUND")
        self.assertGreaterEqual(len(result["git"]["worktrees"]), 2)
        self.assertIn("task/example", [item["branch"] for item in result["git"]["worktrees"]])

    def test_audit_is_read_only_and_detects_godot_marker_without_guessing_exact_version(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "project"
            init_repo(root)
            (root / "project.godot").write_text(
                '[application]\nconfig/features=PackedStringArray("4.7", "GL Compatibility")\n',
                encoding="utf-8",
            )
            git(root, "add", "project.godot")
            git(root, "commit", "-m", "add project marker")
            before = git(root, "status", "--porcelain=v2", "--branch").stdout
            result = audit(root)
            after = git(root, "status", "--porcelain=v2", "--branch").stdout
        self.assertEqual(before, after)
        self.assertEqual(result["project_probe"]["status"], "FOUND")
        self.assertEqual(result["project_probe"]["engine"], "godot")
        self.assertIsNone(result["project_probe"]["version"])
        self.assertEqual(result["project_probe"]["version_status"], "compatibility_hint_only")
        self.assertFalse(result["mutated_files"])

    def test_non_git_project_is_blocked_for_mutation(self):
        with tempfile.TemporaryDirectory() as temp:
            result = audit(temp)
        self.assertEqual(result["git"]["status"], "ABSENT")
        self.assertEqual(result["safety"]["verdict"], "BLOCKED_NO_GIT")
        self.assertFalse(result["safety"]["can_create_worktree"])
        self.assertFalse(result["safety"]["can_edit_in_place"])


if __name__ == "__main__":
    unittest.main()
