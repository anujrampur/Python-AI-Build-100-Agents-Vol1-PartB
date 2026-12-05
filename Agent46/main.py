import argparse
from guardrails import SafeAgent

def main():
    p = argparse.ArgumentParser(description="Guardrails and human approval demo")
    p.add_argument("--request", required=True, help="What should the agent do?")
    p.add_argument("--approve", action="store_true", help="Record human approval (restricted actions still blocked)")
    args = p.parse_args()
    try:
        decision, status = SafeAgent().handle(args.request, args.approve)
    except (ValueError, TypeError) as exc:
        p.error(str(exc))
    print("=== GUARDRAIL DECISION ===")
    print(f"Action: {decision.action}")
    print(f"Risk: {decision.risk}")
    print(f"Allowed automatically: {decision.allowed}")
    print(f"Human approval required: {decision.approval_required}")
    print(f"Reason: {decision.reason}")
    print("\n=== APPROVAL STATUS ===")
    print(status)
    print("\nNo restricted action was executed by this demo.")

if __name__ == "__main__":
    main()

