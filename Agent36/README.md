# Agent 36 — Task Planner Agent

## Story
A teacher-turned-developer has a large goal—build a student management app—but doesn't know where to start. The Task Planner Agent turns a goal into smaller, ordered steps and produces a checklist with dependencies.

## Interactive challenge
Goal: "Build a school student management app."
Write down 3 first steps. Would database design happen before student attendance screens? Why?

## What it does
- Creates a structured plan using local templates and simple keyword rules.
- Adds sequential task IDs, priorities, and dependency hints.
- Saves a Markdown checklist.
- Does not execute tasks or change project files.

## Setup
Python 3.10+; no external dependencies.
```bash
python -m venv .venv
# PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python main.py
python main.py "Build a school student management system"
python main.py "Create a blog" --output output/plan.md
```

## Limitations
The planner is rule-based, not an LLM. Its templates provide a starter plan; adapt tasks, dependencies, and priorities to the actual project.

## Tests
Run tests from the Agent36 folder:
```bash
python -m unittest discover -v
```

The project uses deterministic templates and keyword rules. Classification is heuristic; review the generated task list before relying on it.
