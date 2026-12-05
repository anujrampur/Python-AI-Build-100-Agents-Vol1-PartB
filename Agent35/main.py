from pathlib import Path
import argparse
from pr_agent import summarize_changes, write_report

ROOT = Path(__file__).parent

def main():
    parser = argparse.ArgumentParser(description="Git change summary and PR draft helper.")
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="Path to Git repository.")
    parser.add_argument("--staged", action="store_true", help="Summarize staged changes.")
    args = parser.parse_args()
    try:
        result = summarize_changes(args.repo, staged=args.staged)
    except RuntimeError as exc:
        print(f"ERROR: {exc}")
        raise SystemExit(2)
    print("GIT SUMMARY AGENT")
    print(result["summary"])
    if not result["diff"]:
        print("No diff found. Nothing to summarize.")
        return
    print("\nSuggested commit message:")
    print(result["commit_message"])
    print("\nPR description draft:")
    print(result["pr_description"])
    write_report(result, ROOT / "output")
    print("\nSaved drafts in output/")

if __name__ == "__main__":
    main()
