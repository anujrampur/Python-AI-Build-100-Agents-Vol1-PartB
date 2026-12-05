import argparse
from agents import SupportManager

def main():
    p = argparse.ArgumentParser(description="Multi-agent customer support triage demo")
    p.add_argument("--message", required=True, help="Customer issue or question")
    args = p.parse_args()
    try:
        ticket, response = SupportManager().handle(args.message)
    except (ValueError, TypeError) as exc:
        p.error(str(exc))
    print("=== CUSTOMER TICKET ===")
    print(ticket.message)
    print("\n=== TRIAGE RESULT ===")
    print(f"Category: {ticket.category}")
    print(f"Confidence: {ticket.confidence}")
    print("\n=== SPECIALIST RESPONSE ===")
    print(response)
    print("\n=== MANAGER NOTE ===")
    print("Review the suggested response and confirm the category before sending.")

if __name__ == "__main__":
    main()

