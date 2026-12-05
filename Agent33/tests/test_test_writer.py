import tempfile
import unittest
import subprocess
import sys
from pathlib import Path
from test_writer import discover_supported_functions, generate_test_file, write_generated_tests

class TestWriterTests(unittest.TestCase):
    def test_detect_supported_functions(self):
        source = "def add(a, b):\n    return a + b\ndef other():\n    pass\n"
        self.assertEqual(discover_supported_functions(source), ["add"])

    def test_unsupported_source_returns_empty(self):
        self.assertEqual(discover_supported_functions("def multiply(a, b): return a*b"), [])

    def test_generates_expected_test_content(self):
        content = generate_test_file(["add", "divide"], "sample_functions.py")
        self.assertIn("test_add_positive_numbers", content)
        self.assertIn("test_divide_by_zero_raises", content)

    def test_write_tests_file(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "source.py"
            out = Path(td) / "generated_tests" / "test_generated.py"
            source.write_text("def add(a,b): return a+b", encoding="utf-8")
            found = write_generated_tests(source, out)
            self.assertEqual(found, ["add"])
            self.assertTrue(out.exists())
            self.assertIn("test_add_positive_numbers", out.read_text(encoding="utf-8"))

    def test_generated_tests_run_from_output_folder(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            data_dir = root / "data"
            generated_dir = root / "generated_tests"
            data_dir.mkdir()
            source = data_dir / "sample_functions.py"
            source.write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
            output = generated_dir / "test_generated.py"
            write_generated_tests(source, output)
            result = subprocess.run(
                [sys.executable, "-m", "unittest", "discover", "-s", str(generated_dir), "-v"],
                capture_output=True, text=True, timeout=15
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("Ran 2 tests", result.stderr)

if __name__ == "__main__":
    unittest.main()
