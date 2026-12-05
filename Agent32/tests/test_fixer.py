import tempfile
import unittest
from pathlib import Path
from fixer import propose_patches, make_diff, apply_patches

class BugFixerTests(unittest.TestCase):
    def test_detect_greet_none_pattern(self):
        source = 'def greet(name):\n    return "Hello, " + name.strip()\n'
        found = propose_patches(source)
        self.assertIn("safe_greet_none", [p["name"] for p in found])

    def test_detect_empty_average_pattern(self):
        source = "def average(values):\n    return sum(values) / len(values)\n"
        found = propose_patches(source)
        self.assertIn("safe_average_empty", [p["name"] for p in found])

    def test_diff_is_generated(self):
        source = 'def greet(name):\n    return "Hello, " + name.strip()\n'
        patch = propose_patches(source)[0]
        self.assertIn("+    if name is None:", make_diff(source, patch))

    def test_patch_application_creates_backup(self):
        source = 'def greet(name):\n    return "Hello, " + name.strip()\n'
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.py"
            path.write_text(source, encoding="utf-8")
            proposals = propose_patches(source)
            applied = apply_patches(path, proposals)
            self.assertEqual(applied, ["safe_greet_none"])
            self.assertTrue(path.with_suffix(".py.bak").exists())
            self.assertIn("if name is None", path.read_text(encoding="utf-8"))

    def test_unmatched_code_unchanged(self):
        source = "def add(a, b):\n    return a + b\n"
        self.assertEqual(propose_patches(source), [])

    def test_ambiguous_patch_fragment_is_skipped(self):
        fragment = 'def greet(name):\n    return "Hello, " + name.strip()'
        source = fragment + "\n\n" + fragment + "\n"
        self.assertEqual(propose_patches(source), [])

    def test_applied_patches_fix_behavior(self):
        source = ('def greet(name):\n    return "Hello, " + name.strip()\n\n'
                  'def average(values):\n    return sum(values) / len(values)\n')
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.py"
            path.write_text(source, encoding="utf-8")
            applied = apply_patches(path, propose_patches(source))
            self.assertEqual(applied, ["safe_greet_none", "safe_average_empty"])
            namespace = {}
            exec(path.read_text(encoding="utf-8"), namespace)
            self.assertEqual(namespace["greet"](None), "Hello, ")
            self.assertEqual(namespace["average"]([2, 4]), 3)
            with self.assertRaises(ValueError):
                namespace["average"]([])

if __name__ == "__main__":
    unittest.main()
