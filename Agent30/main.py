from pathlib import Path
from insights_agent import run_agent

ROOT = Path(__file__).parent

def main():
    result = run_agent(ROOT / "data" / "sales.csv", ROOT / "output")
    print("BUSINESS INSIGHTS AGENT COMPLETE")
    print(f"Total revenue: {result['total_revenue']:,.2f}")
    print(f"Units sold: {result['total_units']:,}")
    print(f"Top product: {result['best_product']}")
    print(f"Best month: {result['best_month']}")
    print(f"Revenue/units correlation: {result['revenue_units_correlation']:.3f}")
    print("\nObservations:")
    for item in result["observations"]:
        print("-", item)
    print("\nReports saved under output/")

if __name__ == "__main__":
    main()
