from pathlib import Path
import sys
from reviewer import review_file, write_outputs

ROOT = Path(__file__).parent

def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "sample_code.py"
    if not target.exists():
        print(f"File not found: {target}")
        raise SystemExit(1)
    result = review_file(target)
    write_outputs(result, ROOT / "output")
    print("CODE REVIEW COMPLETE")
    print(f"File: {target}")
    print(f"Findings: {result['finding_count']}")
    for item in result["findings"]:
        print(f"[{item['severity']}] Line {item['line']} - {item['category']}: {item['message']}")
    print("Reports: output/review.md and output/review.json")

if __name__ == "__main__":
    main()
