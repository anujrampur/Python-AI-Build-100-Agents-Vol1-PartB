import argparse
from pathlib import Path
from team import ManagerWorkerTeam

def main():
    parser = argparse.ArgumentParser(description="Managerâ€“Worker multi-agent demo")
    parser.add_argument("--goal", required=True, help="Overall project goal")
    parser.add_argument("--output", default="team_report.md", help="Report output path")
    parser.add_argument("--dry-run", action="store_true", help="Preview report without writing")
    args = parser.parse_args()
    try:
        tasks, results, report = ManagerWorkerTeam().run(args.goal)
    except (ValueError, TypeError) as exc:
        parser.error(str(exc))
    print("=== TASK ASSIGNMENTS ===")
    for task in tasks:
        print(f"{task.task_id}: {task.title} -> {task.role} worker")
    print("\n=== TEAM REPORT ===\n")
    print(report)
    if args.dry_run:
        print("\nDry run: no file written.")
    else:
        output = Path(args.output)
        try:
            output.write_text(report, encoding="utf-8")
        except OSError as exc:
            parser.error(f"Could not save report: {exc}")
        print(f"\nSaved report: {output.resolve()}")

if __name__ == "__main__":
    main()


