import argparse
from assistant_core import handle_request, get_stats

def main():
    parser = argparse.ArgumentParser(description="Agent 50 Personal Super Assistant")
    parser.add_argument("request", nargs="?", help="Your assistant request or 'stats'")
    args = parser.parse_args()
    if args.request == "stats":
        print("=== ASSISTANT STATS ===")
        print(get_stats())
    elif args.request:
        result = handle_request(args.request)
        print(f"Intent: {result['intent']}")
        print(f"Status: {result['status']}")
        print(result["reply"])
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
