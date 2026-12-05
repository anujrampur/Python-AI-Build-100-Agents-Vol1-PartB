import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from team import ManagerAgent, WorkerAgent, ManagerWorkerTeam, Task


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class Agent43Tests(unittest.TestCase):
    def test_manager_creates_three_tasks(self):
        tasks = ManagerAgent().create_tasks("Build a website")
        self.assertEqual(len(tasks), 3)
        self.assertEqual({t.role for t in tasks}, {"research", "planning", "writing"})

    def test_empty_and_non_string_goals_rejected(self):
        with self.assertRaises(ValueError):
            ManagerAgent().create_tasks(" ")
        with self.assertRaises(TypeError):
            ManagerAgent().create_tasks(None)

    def test_assigns_to_matching_workers(self):
        tasks = ManagerAgent().create_tasks("Launch")
        workers = {role: WorkerAgent(role) for role in ("research", "planning", "writing")}
        result = ManagerAgent().assign(tasks, workers)
        self.assertEqual(set(result), {"T1", "T2", "T3"})

    def test_missing_worker_rejected(self):
        task = Task("T1", "research", "Research", "Find information")
        with self.assertRaises(ValueError):
            ManagerAgent().assign([task], {})

    def test_duplicate_task_ids_rejected(self):
        tasks = [Task("T1", "research", "Research", "Find"),
                 Task("T1", "planning", "Plan", "Plan")]
        workers = {"research": WorkerAgent("research"), "planning": WorkerAgent("planning")}
        with self.assertRaisesRegex(ValueError, "Duplicate task ID"):
            ManagerAgent().assign(tasks, workers)

    def test_worker_role_mismatch_rejected(self):
        task = Task("T1", "planning", "Plan", "Plan: Demo")
        with self.assertRaises(ValueError):
            WorkerAgent("research").work(task)

    def test_worker_returns_role_specific_output(self):
        task = Task("T1", "planning", "Plan", "Plan: Demo project")
        output = WorkerAgent("planning").work(task)
        self.assertIn("Action plan", output)
        self.assertIn("deadlines", output.lower())

    def test_team_assembles_report(self):
        tasks, results, report = ManagerWorkerTeam().run("School website launch")
        self.assertIn("Manager–Worker Report", report)
        self.assertEqual(len(results), 3)
        self.assertIn("Research checklist", report)
        self.assertIn("Report outline", report)

    def test_cli_dry_run_does_not_create_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_path = Path(tmp) / "report.md"
            result = subprocess.run(
                [sys.executable, str(PROJECT_ROOT / "main.py"), "--goal", "Demo goal",
                 "--output", str(output_path), "--dry-run"],
                cwd=tmp, capture_output=True, text=True, check=True,
            )
            self.assertIn("Dry run: no file written.", result.stdout)
            self.assertFalse(output_path.exists())

    def test_cli_writes_report_when_not_dry_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_path = Path(tmp) / "report.md"
            subprocess.run(
                [sys.executable, str(PROJECT_ROOT / "main.py"), "--goal", "Demo goal",
                 "--output", str(output_path)],
                cwd=tmp, capture_output=True, text=True, check=True,
            )
            self.assertTrue(output_path.is_file())
            self.assertIn("Manager–Worker Report", output_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
