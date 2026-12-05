import tempfile
import unittest
from pathlib import Path
from planner import build_plan, infer_project_type, render_markdown, save_plan

class PlannerTests(unittest.TestCase):
    def test_school_goal_classified(self):
        self.assertEqual(infer_project_type("Build school attendance app"), "school_app")

    def test_web_goal_classified(self):
        self.assertEqual(infer_project_type("Create a blog website"), "web_app")

    def test_data_goal_classified(self):
        self.assertEqual(infer_project_type("Analyze sales data dashboard"), "data_project")

    def test_unknown_goal_general_template(self):
        tasks = build_plan("Organize my garage")
        self.assertGreaterEqual(len(tasks), 4)
        self.assertEqual(tasks[0]["priority"], "high")

    def test_empty_goal_rejected(self):
        with self.assertRaises(ValueError):
            build_plan("   ")

    def test_ids_and_dependencies_are_consistent(self):
        tasks = build_plan("Build student management system")
        self.assertEqual([t["id"] for t in tasks], list(range(1, len(tasks)+1)))
        for t in tasks:
            self.assertTrue(all(d < t["id"] for d in t["depends_on"]))

    def test_markdown_contains_checklist(self):
        tasks = build_plan("Build school app")
        md = render_markdown("Build school app", tasks)
        self.assertIn("- [ ] **T01**", md)
        self.assertIn("Depends on:", md)

    def test_save_plan_creates_file(self):
        tasks = build_plan("Build school app")
        md = render_markdown("Build school app", tasks)
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "nested" / "plan.md"
            save_plan(md, out)
            self.assertTrue(out.exists())
            self.assertIn("Project Plan", out.read_text(encoding="utf-8"))

    def test_student_loan_goal_not_classified_as_school_app(self):
        self.assertEqual(infer_project_type("Build a student loan calculator"), "general")

    def test_cli_saved_path_message_has_real_newline(self):
        import subprocess, sys
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "plan.md"
            result = subprocess.run(
                [sys.executable, "main.py", "Organize my garage", "--output", str(out)],
                capture_output=True, text=True, check=True
            )
            self.assertIn("\nSaved plan to:", result.stdout)
            self.assertNotIn("\\nSaved plan to:", result.stdout)
            self.assertTrue(out.exists())

if __name__ == "__main__":
    unittest.main()
