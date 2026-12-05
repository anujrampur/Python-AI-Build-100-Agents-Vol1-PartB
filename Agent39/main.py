import argparse
from pathlib import Path
from researcher import read_sources, build_report, save_report

def main():
    parser = argparse.ArgumentParser(description="Organize local source notes into a research report.")
    parser.add_argument("question", help="Research question.")
    parser.add_argument("--input", type=Path, default=Path("sources.txt"), help="Source notes text file.")
    parser.add_argument("--output", type=Path, default=Path("research_report.md"), help="Report path.")
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("Input and output paths must be different; refusing to overwrite source notes.")
    try:
        sources = read_sources(args.input)
        report = build_report(args.question, sources)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(report)
    save_report(report, args.output)
    print(f"\nSaved research report: {args.output}")

if __name__ == "__main__":
    main()
