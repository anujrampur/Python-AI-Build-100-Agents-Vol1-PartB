import argparse
import re
from agents import WriterReviewerTeam

def main():
    parser = argparse.ArgumentParser(description="Writer + Reviewer multi-agent prototype")
    parser.add_argument("--topic", required=True)
    parser.add_argument("--audience", default="beginners")
    parser.add_argument("--format", choices=["markdown", "text"], default="markdown")
    parser.add_argument("--output")
    args = parser.parse_args()

    team = WriterReviewerTeam()
    try:
        draft, review = team.run(args.topic, args.audience)
    except ValueError as exc:
        parser.error(str(exc))

    print("=== WRITER AGENT: DRAFT ===")
    print(draft.text)
    print("=== REVIEWER AGENT: CHECKLIST ===")
    for name, ok in review["checks"].items():
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
    print(f"Checklist score: {review['score']}%")
    print("Suggestions:")
    for suggestion in review["suggestions"]:
        print(f"- {suggestion}")

    if args.output:
        content = draft.text if args.format == "markdown" else re.sub(r"(?m)^#{1,6}\s*", "", draft.text)
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Draft saved: {args.output}")
        except OSError as exc:
            parser.error(f"Could not save draft: {exc}")

if __name__ == "__main__":
    main()
