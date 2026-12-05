from pathlib import Path
import argparse
from planner import build_plan, render_markdown, save_plan

DEFAULT_GOAL = "Build a school student management app"

def main():
    parser = argparse.ArgumentParser(description="Turn a project goal into a task checklist.")
    parser.add_argument("goal", nargs="?", default=DEFAULT_GOAL, help="Project goal in plain language.")
    parser.add_argument("--output", type=Path, default=Path("output/plan.md"), help="Output Markdown path.")
    args = parser.parse_args()
    try:
        tasks = build_plan(args.goal)
    except ValueError as exc:
        parser.error(str(exc))
    markdown = render_markdown(args.goal.strip(), tasks)
    print(markdown)
    save_plan(markdown, args.output)
    print(f"\nSaved plan to: {args.output}")

if __name__ == "__main__":
    main()
