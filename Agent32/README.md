# Agent 32 — Bug Fixer Agent

## Story
A teammate reports: “The app crashes when I enter blank input.” The error message is vague and the developer is tempted to edit code quickly. This agent follows a controlled workflow: diagnose a known issue, propose a small patch, and run tests. It never silently edits the user's project.

## Interactive challenge
```python
def greet(name):
    return "Hello, " + name.strip()
```
What happens if `name` is `None`? Predict the error before running the tests.

## What it does
- Loads a small target Python file
- Recognizes selected beginner-level bug patterns
- Produces proposed fixes as a unified diff
- Applies a patch only when you explicitly request `--apply`
- Runs tests only when you explicitly request `--test` (uses unittest discovery)
- Creates backups before applying changes
- Skips a patch if its exact source fragment appears more than once (ambiguous match)

This demo is deliberately limited: fixes are pattern-specific, and the patch is only applied when its exact expected source fragment is found. Review the diff and run your tests before accepting any patch.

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
python main.py data/buggy_sample.py
```
Show proposed patch only:
```bash
python main.py data/buggy_sample.py
```
Apply the matching patch:
```bash
python main.py data/buggy_sample.py --apply
```
Run the **Bug Fixer Agent's own tests** after applying:
```bash
python main.py data/buggy_sample.py --apply --test
```
Note: `--test` runs this agent's test suite, not the target project's tests. If tests fail, the target file is not automatically rolled back; restore the `.bak` backup manually if needed.
