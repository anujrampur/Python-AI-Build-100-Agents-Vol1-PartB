from pathlib import Path
from chart_agent import run_agent

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "sales.csv"
OUTPUT = ROOT / "output"

def main():
    result = run_agent(DATA, OUTPUT)
    print("CHART & DASHBOARD AGENT COMPLETE")
    print(f"Rows analyzed: {result['profile']['rows']}")
    print("Numeric columns:", ", ".join(result["profile"]["numeric_columns"]))
    print("Suggested charts:", len(result["suggested_charts"]))
    print("Charts created:")
    for chart in result["charts_created"]:
        print(" -", chart)
    print("Report:", OUTPUT / "dashboard_report.json")

if __name__ == "__main__":
    main()
