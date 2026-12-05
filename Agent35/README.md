# Agent 35 — Git Commit & PR Summary Agent

## Story
A team member pushes a feature branch. The PR description is empty, and the commit message says “updates.” The reviewer has to discover what changed. This agent helps summarize tracked Git changes into a suggested commit message and PR description.

## Interactive challenge
If a diff adds input validation and 3 unit tests, which is a clearer commit message?
- `updates`
- `Add input validation and tests`
Why?

## What it does
- Reads `git diff` for unstaged changes, or optionally staged changes.
- Gets changed-file list.
- Creates a local heuristic summary, commit-message suggestion, and PR draft.
- Does **not** commit, push, create a PR, or modify the repository.
- Refuses to summarize when there are no diffs.

## Setup
Python 3.10+
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
Inside a Git repo:
```bash
python main.py
```
Review staged changes:
```bash
python main.py --staged
```

## Tests
From the project root:
```bash
python -m unittest discover -v
```

## Notes
This is a local, heuristic MVP. It does not use an LLM and may miss nuance. Always inspect the actual diff and edit the summary before sending it to a team.
