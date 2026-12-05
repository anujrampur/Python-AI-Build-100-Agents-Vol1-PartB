# Agent 30 — Business Insights Agent

## Story
A small stationery shop owner sees monthly revenue and unit sales in a spreadsheet. Sales are changing, but the owner doesn't know which product is driving growth, which month was strongest, or what to investigate next. This agent turns raw sales data into understandable insights and suggested next steps.

## Interactive challenge
Look at the sample data and ask:
- Which product appears to be driving revenue?
- Which month is strongest?
- Does revenue move with units sold?
- What additional data would help explain the pattern?

## Features
- Loads CSV data
- Computes totals, averages, best month, best product, and revenue/unit relationship
- Generates evidence-grounded observations
- Suggests follow-up questions (not definitive business decisions)
- Saves JSON insights and Markdown report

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
Reports are saved in `output/`.

## Input validation
The dataset must include `month`, `product`, `revenue`, and `units`. Month values must be full English month names (January–December). Revenue and units must be numeric and non-missing; month and product must also be non-missing. Numeric text values in CSV are accepted and converted for charting. Invalid inputs are rejected with a clear error instead of silently ignored.

## Limitations
Insights are descriptive and based only on the sample dataset. Correlation does not prove causation. The agent does not forecast or provide financial advice.
