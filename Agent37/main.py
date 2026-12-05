from pathlib import Path
import argparse
from executor import run_plan, render_results

ROOT = Path(__file__).parent

def main():
    parser = argparse.ArgumentParser(description="Plan-and-Execute Agent (safe, allowlisted file tasks).")
    parser.add_argument("goal", help="Goal containing 'README' and/or 'checklist'.")
    parser.add_argument("--dry-run", action="store_true", help="Preview tasks without writing files.")
    parser.add_argument("--workspace", type=Path, default=ROOT / "workspace", help="Output workspace.")
    args = parser.parse_args()
    try:
        results = run_plan(args.goal, args.workspace, dry_run=args.dry_run)
    except ValueError as exc:
        parser.error(str(exc))
    report = render_results(results)
    print(report)
    if not args.dry_run:
        report_path = ROOT / "execution_report.txt"
        report_path.write_text(report, encoding="utf-8")
        print(f"\nSaved execution report: {report_path}")

if __name__ == "__main__":
    main()
