# Agent 28 — Chart & Dashboard Agent

## Story
A school coordinator has cleaned the school's marks dataset and now needs to understand it at a glance. Instead of manually deciding what chart to create, this agent inspects columns and suggests sensible chart types, then generates visualizations and a summary.

## Interactive challenge
Which chart would you use for:
- comparing marks by subject (bar chart)
- understanding a distribution of marks (histogram)
- seeing how two numeric variables relate (scatter plot)

## Features
- Loads CSV data with pandas
- Profiles columns
- Suggests charts based on data types
- Creates selected charts automatically
- Adds a line-chart suggestion for month/date/day/week fields and orders recognized months or dates chronologically
- Writes a summary JSON report

## Setup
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
Charts and report are written under `output/`.
