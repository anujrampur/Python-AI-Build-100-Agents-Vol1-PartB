import argparse
from agents import DebateTeam

def main():
    p = argparse.ArgumentParser(description="Two sides debate and a judge evaluates structure")
    p.add_argument("--topic", required=True)
    p.add_argument("--position-a", required=True)
    p.add_argument("--position-b", required=True)
    args = p.parse_args()
    try:
        a, b, verdict = DebateTeam().run(args.topic, args.position_a, args.position_b)
    except (ValueError, TypeError) as exc:
        p.error(str(exc))
    print(f"TOPIC: {args.topic}\n")
    print(a.text, "\n")
    print(b.text, "\n")
    print("=== JUDGE CHECKLIST ===")
    for side, checks in (("A", verdict["checks_a"]), ("B", verdict["checks_b"])):
        print(f"Side {side}:")
        for name, passed in checks.items():
            print(f"  {'PASS' if passed else 'FAIL'}: {name}")
    print(f"Checklist coverage score: {verdict['score']}%")
    print(f"Label: {verdict['label']}")
    print("=== NEUTRAL SYNTHESIS ===")
    print(verdict["synthesis"])

if __name__ == "__main__":
    main()

