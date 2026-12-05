import argparse
from pathlib import Path
from tracker import GoalTracker

DEFAULT_DB = Path(__file__).parent / "goals.json"

def main():
    parser = argparse.ArgumentParser(description="Local milestone-based goal tracker.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="JSON database path.")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Add a goal")
    add.add_argument("title")
    add.add_argument("--milestones", required=True, help="Milestones separated by semicolons")

    sub.add_parser("list", help="List goals")

    update = sub.add_parser("update", help="Update a milestone status")
    update.add_argument("goal_id", type=int)
    update.add_argument("milestone_number", type=int, help="1-based milestone number")
    update.add_argument("status", choices=["pending", "in_progress", "completed", "blocked"])
    update.add_argument("--note", default="")

    show = sub.add_parser("show", help="Show one goal in detail")
    show.add_argument("goal_id", type=int)

    args = parser.parse_args()
    try:
        tracker = GoalTracker(args.db)
        if args.command == "add":
            milestones = args.milestones.split(";")
            goal = tracker.add_goal(args.title, milestones)
            print(f"Added goal #{goal['id']}: {goal['title']}")
        elif args.command == "list":
            print(tracker.list_report())
        elif args.command == "update":
            milestone = tracker.update_milestone(args.goal_id, args.milestone_number, args.status, args.note)
            print(f"Updated milestone: [{milestone['status'].upper()}] {milestone['title']}")
        elif args.command == "show":
            print(tracker.show_report(args.goal_id))
    except ValueError as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
