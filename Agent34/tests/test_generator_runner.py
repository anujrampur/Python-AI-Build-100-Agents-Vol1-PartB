import tempfile
import unittest
from pathlib import Path

from generator_runner import generate_code, save_code, run_code


class GeneratorRunnerTests(unittest.TestCase):
    def test_known_template_generates_code(self):
        code = generate_code("calculator")
        self.assertIn("def calculate", code)
        self.assertIn("Cannot divide by zero", code)

    def test_unknown_template_rejected(self):
        with self.assertRaises(ValueError):
            generate_code("arbitrary")

    def test_saves_generated_source(self):
        with tempfile.TemporaryDirectory() as td:
            path = save_code("print('hi')", Path(td))
            self.assertTrue(path.exists())
            self.assertEqual(path.read_text(encoding="utf-8"), "print('hi')")

    def test_template_is_syntax_valid(self):
        compile(generate_code("calculator"), "<generated>", "exec")


    def test_generated_calculator_runs_and_outputs_expected_results(self):
        with tempfile.TemporaryDirectory() as td:
            script = save_code(generate_code("calculator"), Path(td))
            result = run_code(script)
            self.assertEqual(result["returncode"], 0)
            self.assertFalse(result["timed_out"])
            self.assertIn("10 + 5 = 15", result["stdout"])
            self.assertIn("10 / 5 = 2.0", result["stdout"])

    def test_run_code_missing_file_returns_clear_error(self):
        with tempfile.TemporaryDirectory() as td:
            result = run_code(Path(td) / "missing.py")
            self.assertEqual(result["returncode"], 1)
            self.assertIn("Script not found", result["stderr"])

    def test_run_code_timeout_is_reported(self):
        with tempfile.TemporaryDirectory() as td:
            script = Path(td) / "slow.py"
            script.write_text("import time\ntime.sleep(2)\n", encoding="utf-8")
            result = run_code(script, timeout_seconds=0.1)
            self.assertTrue(result["timed_out"])
            self.assertIsNone(result["returncode"])

    def test_timeout_must_be_positive(self):
        with self.assertRaises(ValueError):
            run_code(Path("does_not_matter.py"), timeout_seconds=0)


if __name__ == "__main__":
    unittest.main()
