import tempfile
import unittest
from pathlib import Path
from executor import plan_from_goal, execute_task, run_plan, render_results

class PlanExecuteTests(unittest.TestCase):
    def test_readme_task_planned(self):
        tasks = plan_from_goal("create a README")
        self.assertEqual(tasks[0]["action"], "create_readme")

    def test_checklist_task_planned(self):
        tasks = plan_from_goal("write checklist")
        self.assertEqual(tasks[0]["action"], "write_checklist")

    def test_unsupported_goal_rejected(self):
        with self.assertRaises(ValueError):
            plan_from_goal("send an email")

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as td:
            workspace = Path(td) / "workspace"
            results = run_plan("README and checklist", workspace, dry_run=True)
            self.assertTrue(all(r["status"] == "preview" for r in results))
            self.assertFalse(workspace.exists())

    def test_execution_creates_files(self):
        with tempfile.TemporaryDirectory() as td:
            workspace = Path(td) / "workspace"
            results = run_plan("README and checklist", workspace)
            self.assertTrue(all(r["status"] == "completed" for r in results))
            self.assertTrue((workspace / "README.md").exists())
            self.assertTrue((workspace / "checklist.md").exists())


    def test_existing_readme_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as td:
            workspace = Path(td) / "workspace"
            workspace.mkdir()
            existing = workspace / "README.md"
            existing.write_text("user content", encoding="utf-8")
            result = execute_task({"id": 1, "action": "create_readme", "description": "Create README"}, workspace)
            self.assertEqual(result["status"], "failed")
            self.assertIn("Refusing to overwrite", result["error"])
            self.assertEqual(existing.read_text(encoding="utf-8"), "user content")

    def test_existing_checklist_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as td:
            workspace = Path(td) / "workspace"
            workspace.mkdir()
            existing = workspace / "checklist.md"
            existing.write_text("my checklist", encoding="utf-8")
            result = execute_task({"id": 1, "action": "write_checklist", "description": "Write checklist"}, workspace)
            self.assertEqual(result["status"], "failed")
            self.assertIn("Refusing to overwrite", result["error"])
            self.assertEqual(existing.read_text(encoding="utf-8"), "my checklist")

    def test_workspace_creation_error_is_reported(self):
        with tempfile.TemporaryDirectory() as td:
            blocker = Path(td) / "not_a_directory"
            blocker.write_text("x", encoding="utf-8")
            workspace = blocker / "workspace"
            result = execute_task({"id": 1, "action": "create_readme", "description": "Create README"}, workspace)
            self.assertEqual(result["status"], "failed")
            self.assertIn("error", result)

    def test_result_report_shows_status(self):
        results = [{"id": 1, "description": "Test task", "status": "completed", "result": "file.txt"}]
        report = render_results(results)
        self.assertIn("COMPLETED", report)
        self.assertIn("file.txt", report)

if __name__ == "__main__":
    unittest.main()
