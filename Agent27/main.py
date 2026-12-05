from pathlib import Path
from cleaner import run_cleaning

ROOT = Path(__file__).parent
INPUT = ROOT / "data" / "messy_students.csv"
OUTPUT = ROOT / "data" / "cleaned_students.csv"
REPORT = ROOT / "data" / "cleaning_report.json"

def main():
    result = run_cleaning(INPUT, OUTPUT, REPORT)
    print("DATA CLEANING COMPLETE")
    print(f"Rows before: {result['before']['row_count']}")
    print(f"Exact duplicates: {result['before']['duplicate_rows']}")
    print(f"Rows after: {result['after']['row_count']}")
    print(f"Blank names: {result['after']['blank_name_rows']}")
    print(f"Invalid/missing ages: {result['after']['invalid_age_values']}")
    print(f"Cleaned file: {OUTPUT}")
    print(f"Report file: {REPORT}")

if __name__ == "__main__":
    main()
