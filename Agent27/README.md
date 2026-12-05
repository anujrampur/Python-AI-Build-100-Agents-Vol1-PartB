# Agent 27 — Data Cleaning Agent

## Story
Maya, a school data coordinator, receives a spreadsheet with student records. Names have inconsistent capitalization, spaces, duplicate entries, missing values, and age values entered as text. Before analysis, she needs a repeatable way to inspect and clean the data.

## Interactive challenge
Before running the agent, identify likely problems in `data/messy_students.csv`:
- duplicate rows
- blank names
- inconsistent capitalization/whitespace
- missing ages
- non-numeric age values

## What this agent does
This beginner-friendly project uses pandas to load a CSV, report quality issues, apply conservative cleaning rules, and save a cleaned CSV plus a report.

## Setup
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python main.py
```

Outputs:
- `data/cleaned_students.csv`
- `data/cleaning_report.json`

The rules are deterministic and do not silently guess missing ages. Blank/invalid ages remain missing and are reported.
