# Agent 31 — Code Reviewer Agent

## Story
A developer opens a pull request late Friday. The code appears to work, but a reviewer must inspect it for correctness, safety, readability, and edge cases. This agent automates a first-pass review checklist, flagging issues with line references and suggested fixes—without pretending its findings are infallible.

## Interactive challenge
Review this snippet before the agent:
```python
def average(numbers):
    return sum(numbers) / len(numbers)
```
What happens when `numbers` is empty? What happens if a value is not numeric? What test would you add?

## Features
- Reads a source file
- Runs Python syntax compilation
- Checks a small set of common review patterns
- Emits findings with severity, line number, message, and suggested fix
- Writes JSON findings and a Markdown review

This is a teaching/demo static reviewer. Pattern checks are heuristic and may produce false positives or miss issues. It is not a replacement for a human review, security audit, tests, or a dedicated linter.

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
python main.py
```
Review the example file in `data/sample_code.py`; optionally pass a different file:
```bash
python main.py path/to/file.py
```
Outputs saved in `output/`.
## Sample-code warning

`data/sample_code.py` intentionally contains insecure example patterns (including a fake hard-coded password and unsafe SQL construction) so the reviewer can demonstrate findings. Do not reuse those examples in real applications or treat the sample credential as real.
