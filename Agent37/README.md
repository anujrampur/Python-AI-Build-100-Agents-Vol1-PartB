# Agent 37 — Plan-and-Execute Agent

## Story
A project plan is useful, but progress stalls if each step still needs manual prompting. This agent takes a small approved plan and executes supported local actions, reporting each step. In this educational version, actions are intentionally limited to safe file-writing tasks.

## Interactive challenge
If a plan contains `create README` and `write checklist`, what should be completed first? How should the agent report a failed step?

## Features
- Plans tasks from a small set of supported keywords.
- Executes only allowlisted task types: create a README and create a checklist file. Existing output files are never overwritten.
- Records task statuses and errors.
- Supports `--dry-run` preview.
- Does not run shell commands or arbitrary code.

## Setup
Python 3.10+, no third-party dependencies.
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
Preview:
```bash
python main.py "create a project README and write a checklist" --dry-run
```
Execute:
```bash
python main.py "create a project README and write a checklist"
```
Output is written under `workspace/` within this project folder.

## Safety
This is a constrained demonstration agent. It does not interpret arbitrary instructions as code, run shell commands, delete files, or access the network. Review the requested actions before execution. If a target file already exists, the agent reports a failure and preserves the existing file.
