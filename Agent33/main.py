from pathlib import Path
import argparse
from test_writer import write_generated_tests

ROOT = Path(__file__).parent

def main():
    parser = argparse.ArgumentParser(description="Generate starter unit tests from supported Python patterns.")
    parser.add_argument("source", type=Path, nargs="?", default=ROOT / "data" / "sample_functions.py")
    args = parser.parse_args()
    if not args.source.exists():
        print(f"Source not found: {args.source}")
        raise SystemExit(2)
    output = ROOT / "generated_tests" / "test_generated.py"
    names = write_generated_tests(args.source, output)
    print("TEST WRITER REPORT")
    print(f"Source file: {args.source}")
    print(f"Supported functions: {names}")
    print(f"Output: {output}")
    print("Review generated tests before executing them.")

if __name__ == "__main__":
    main()
