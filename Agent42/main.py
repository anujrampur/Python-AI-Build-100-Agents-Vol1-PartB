import argparse
from agents import ResearchWriterEditorTeam

def main():
    p = argparse.ArgumentParser(description="Researcher + Writer + Editor team")
    p.add_argument("--topic", required=True)
    p.add_argument("--notes", required=True, help="Research notes, separated by lines")
    p.add_argument("--audience", default="general readers")
    p.add_argument("--output")
    args = p.parse_args()
    team = ResearchWriterEditorTeam()
    try:
        brief, draft, final, edits = team.run(args.topic, args.notes, args.audience)
    except ValueError as exc:
        p.error(str(exc))

    print("=== RESEARCHER: BRIEF ===")
    for i, note in enumerate(brief.notes, 1):
        print(f"{i}. {note}")
    print("\n=== WRITER: FIRST DRAFT ===")
    print(draft.text)
    print("=== EDITOR: CHANGE LOG ===")
    for edit in edits:
        print(f"- {edit}")
    print("\n=== FINAL ARTICLE ===")
    print(final.text)
    if args.output:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(final.text)
            print(f"Saved final article to: {args.output}")
        except OSError as exc:
            p.error(f"Could not save article: {exc}")

if __name__ == "__main__":
    main()
