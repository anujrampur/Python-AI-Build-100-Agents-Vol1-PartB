from pathlib import Path
import argparse
from generator_runner import generate_code, save_code, run_code

ROOT = Path(__file__).parent

def main():
    parser = argparse.ArgumentParser(description="Template-based code generator with opt-in execution.")
    parser.add_argument("template", choices=["calculator"])
    parser.add_argument("--run", action="store_true", help="Execute generated code (trusted code only).")
    args = parser.parse_args()

    code = generate_code(args.template)
    path = save_code(code, ROOT / "workspace")
    print("GENERATED CODE PREVIEW")
    print("=" * 24)
    print(code)
    print(f"Saved to: {path}")
    if not args.run:
        print("Execution skipped. Add --run only if you understand and trust this code.")
        return
    result = run_code(path)
    print("\nRUN RESULT")
    print(f"Return code: {result['returncode']}")
    print(f"Timed out: {result['timed_out']}")
    print("STDOUT:")
    print(result["stdout"])
    if result["stderr"]:
        print("STDERR:")
        print(result["stderr"])
    if result["returncode"] not in (0, None):
        raise SystemExit(result["returncode"])

if __name__ == "__main__":
    main()
