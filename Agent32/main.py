from pathlib import Path
import argparse
from fixer import propose_patches, make_diff, apply_patches, run_tests

ROOT = Path(__file__).parent

def main():
    parser = argparse.ArgumentParser(description="Pattern-based Bug Fixer Agent (review patches first).")
    parser.add_argument("target", type=Path, nargs="?", default=ROOT / "data" / "buggy_sample.py")
    parser.add_argument("--apply", action="store_true", help="Apply detected patches after creating a backup.")
    parser.add_argument("--test", action="store_true", help="Run unittest discovery in tests/ after applying.")
    args = parser.parse_args()

    if not args.target.exists():
        print(f"Target not found: {args.target}")
        raise SystemExit(2)

    source = args.target.read_text(encoding="utf-8")
    proposals = propose_patches(source)
    print("BUG FIXER REPORT")
    print(f"Target: {args.target}")
    if not proposals:
        print("No supported bug patterns found.")
        return

    for patch in proposals:
        print(f"\nDetected: {patch['name']} — {patch['description']}")
        print(make_diff(source, patch, str(args.target)))

    if args.apply:
        applied = apply_patches(args.target, proposals)
        print(f"\nApplied patches: {applied}")
        print(f"Backup: {args.target.with_suffix(args.target.suffix + '.bak')}")
        if args.test:
            result = run_tests(ROOT / "tests")
            print(result.stdout)
            print(result.stderr)
            print(f"Test exit code: {result.returncode}")
            if result.returncode != 0:
                print("WARNING: Agent tests failed after patching. The target file was not automatically rolled back.")
            raise SystemExit(result.returncode)

    if not args.apply:
        print("\nReview the proposed diff. To apply it, rerun with --apply.")
    elif not args.test:
        print("\nPatch applied. Run tests manually or rerun with --test.")

if __name__ == "__main__":
    main()
