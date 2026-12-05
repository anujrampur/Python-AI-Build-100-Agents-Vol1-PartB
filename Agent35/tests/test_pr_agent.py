import tempfile
import unittest
import subprocess
from pathlib import Path
from pr_agent import summarize_changes, run_git

def init_repo(path: Path):
    subprocess.run(["git", "init"], cwd=path, capture_output=True, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=path, capture_output=True, check=True)
    subprocess.run(["git", "config", "user.name", "Test User"], cwd=path, capture_output=True, check=True)
    (path / "hello.py").write_text("print('hello')\\n", encoding="utf-8")
    subprocess.run(["git", "add", "hello.py"], cwd=path, capture_output=True, check=True)
    subprocess.run(["git", "commit", "-m", "initial"], cwd=path, capture_output=True, check=True)

class GitSummaryTests(unittest.TestCase):
    def test_no_changes_returns_empty(self):
        with tempfile.TemporaryDirectory() as td:
            init_repo(Path(td))
            result = summarize_changes(Path(td))
            self.assertEqual(result["changed_files"], [])
            self.assertEqual(result["commit_message"], "")

    def test_unstaged_diff_summarized(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td); init_repo(repo)
            (repo / "hello.py").write_text("print('hello')\\nprint('bye')\\n", encoding="utf-8")
            result = summarize_changes(repo)
            self.assertIn("hello.py", result["changed_files"])
            self.assertIn("added", result["summary"])

    def test_staged_diff_summarized(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td); init_repo(repo)
            (repo / "hello.py").write_text("print('changed')\\n", encoding="utf-8")
            subprocess.run(["git", "add", "hello.py"], cwd=repo, check=True, capture_output=True)
            result = summarize_changes(repo, staged=True)
            self.assertIn("hello.py", result["changed_files"])

    def test_non_git_directory_error(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(RuntimeError):
                summarize_changes(Path(td))

    def test_write_report_creates_three_files(self):
        from pr_agent import write_report
        with tempfile.TemporaryDirectory() as td:
            output = Path(td) / "report"
            result = {
                "summary": "Sample summary",
                "commit_message": "Sample commit",
                "pr_description": "Sample PR description",
            }
            write_report(result, output)
            self.assertEqual((output / "change_summary.txt").read_text(encoding="utf-8").strip(), "Sample summary")
            self.assertEqual((output / "commit_suggestion.txt").read_text(encoding="utf-8").strip(), "Sample commit")
            self.assertEqual((output / "pr_description.md").read_text(encoding="utf-8"), "Sample PR description")

    def test_deleted_file_counts_removed_lines(self):
        with tempfile.TemporaryDirectory() as td:
            repo = Path(td)
            init_repo(repo)
            (repo / "hello.py").unlink()
            result = summarize_changes(repo)
            self.assertIn("hello.py", result["changed_files"])
            self.assertIn("removed", result["summary"])
            self.assertGreater(result["pr_description"].count("Lines removed:"), 0)

if __name__ == "__main__":
    unittest.main()

