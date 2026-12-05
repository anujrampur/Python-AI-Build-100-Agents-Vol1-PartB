# Agent 40 — Goal-Tracking Agent

## Story
A goal without progress visibility often gets abandoned. This agent keeps a small local goal list with milestones, status, and notes.

## Challenge
If a milestone is blocked, should it be counted as complete? No—record it as blocked, and identify the blocker.

## Features
- Create goals with milestones.
- Track milestone status: pending, in_progress, completed, blocked.
- Update milestone status and blocker notes.
- Calculate progress based only on completed milestones.
- Persist data in a JSON file.
- List goals in a compact report.
- No external services or dependencies.

## Setup
Python 3.10+.
```bash
python -m venv .venv
# PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Commands
```bash
python main.py add "Learn FastAPI" --milestones "Read docs;Build a demo;Write tests"
python main.py list
python main.py update 1 2 completed
python main.py update 1 3 blocked --note "Waiting for API credentials"
python main.py show 1
```

## Data
By default, stores goals in `goals.json` in this folder. Use `--db` to choose another JSON file.

## Limitations
This is a local goal tracker, not an autonomous project manager. It does not send reminders or modify external task systems. Progress is a simple percentage of milestones marked completed. Target dates and reminders are not implemented.
