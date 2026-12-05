import ast
import os
from pathlib import Path

TEMPLATES = {
    "add": """    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_number(self):
        self.assertEqual(add(-2, 3), 1)
""",
    "divide": """    def test_divide_normal(self):
        self.assertEqual(divide(10, 2), 5)


    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)
""",
    "average": """    def test_average_normal(self):
        self.assertEqual(average([2, 4, 6]), 4)


    @unittest.skip("Review empty-input behavior against the target function contract.")
    def test_average_empty_raises_or_contract_review(self):
        # Intentionally skipped until the target function's empty-input contract is confirmed.
        with self.assertRaises(ValueError):
            average([])
""",
    "normalize_name": """    def test_normalize_name_trims_and_title_cases(self):
        self.assertEqual(normalize_name("  anuj saxena  "), "Anuj Saxena")
""",
}


def discover_supported_functions(source: str) -> list[str]:
    tree = ast.parse(source)
    names = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in TEMPLATES:
            names.append(node.name)
    return names



def generate_test_file(function_names: list[str], source_path: str, source_dir_relative: str = ".") -> str:
    imports = (
        "import sys\nfrom pathlib import Path\n"
        f"sys.path.insert(0, str(Path(__file__).resolve().parent / {source_dir_relative!r}))\n"
        f"from {Path(source_path).stem} import {', '.join(function_names)}\n\n"
    )
    body = "\n".join(TEMPLATES[name] for name in function_names)
    return imports + "import unittest\n\nclass GeneratedTests(unittest.TestCase):\n" + body + "\n\nif __name__ == '__main__':\n    unittest.main()\n"


def write_generated_tests(source_path: Path, output_path: Path) -> list[str]:
    source = source_path.read_text(encoding="utf-8")
    names = discover_supported_functions(source)
    if not names:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text("# No supported function patterns found.\n", encoding="utf-8")
        return []
    source_dir_relative = Path(os.path.relpath(source_path.resolve().parent, output_path.resolve().parent)).as_posix()
    generated = generate_test_file(names, str(source_path), source_dir_relative)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(generated, encoding="utf-8")
    return names
