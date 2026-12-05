# Agent 33 — Test Writer Agent

## Story
A developer fixes a function and is ready to push—but there are no tests. A teammate asks: “How do we know the change won't break edge cases?” This agent generates starter tests from a small set of recognized function patterns.

## Interactive challenge
What should we test for `def divide(a, b): return a / b`? Think about ordinary values, zero divisor, and non-numeric input.

## What it does
- Parses a Python file using AST (does not execute the target file).
- Finds selected simple function definitions.
- Generates a unittest file with safe placeholder test cases for recognized patterns.
- Writes output to `generated_tests/test_generated.py`.
- Uses pattern templates, not an LLM; generated tests may need adjustment to match the intended contract.

## Safety
Target source is parsed, not executed. This demo supports a few patterns (addition, division, average, string normalization). It creates tests only for functions matching supported patterns and leaves unsupported functions out. Review and run generated tests in a separate sandbox or trusted environment.

## Setup
Python 3.10+
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python main.py data/sample_functions.py
```

## Run generated tests
After generating tests, execute them from the project root with:
```bash
python -m unittest discover -s generated_tests -v
```
The generated empty-average test is intentionally skipped until you review the target function's contract.
