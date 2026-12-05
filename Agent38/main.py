import argparse
from critic import evaluate_draft, render_report

DEFAULT_DRAFT = "The project includes setup instructions, tests, and known limitations."
DEFAULT_CRITERIA = ["setup instructions", "tests", "limitations", "security"]

def main():
    parser = argparse.ArgumentParser(description="Evaluate a draft against explicit checklist phrases.")
    parser.add_argument("--draft", default=DEFAULT_DRAFT, help="Draft text to evaluate.")
    parser.add_argument("--criteria", nargs="+", default=DEFAULT_CRITERIA, help="Checklist phrases.")
    args = parser.parse_args()
    try:
        results = evaluate_draft(args.draft, args.criteria)
    except ValueError as exc:
        parser.error(str(exc))
    print(render_report(results))

if __name__ == "__main__":
    main()
