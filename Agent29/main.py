from pathlib import Path
from research_agent import run_research

ROOT = Path(__file__).parent
OUT = ROOT / "output" / "research_report.md"

def main():
    question = input("What would you like to research? ").strip()
    if not question:
        print("Please enter a research question.")
        return
    print("\nSearching and preparing a source-grounded report...\n")
    try:
        report, sources = run_research(question)
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(report, encoding="utf-8")
        print(report)
        print(f"\nSources retrieved: {len(sources)}")
        print(f"Report saved to: {OUT}")
    except Exception as exc:
        print(f"Research failed: {exc}")

if __name__ == "__main__":
    main()
