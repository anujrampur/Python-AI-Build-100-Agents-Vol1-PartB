import argparse
import time
from agent import run_agent
from monitor import make_record, append_log, read_logs, summarize_logs

def execute(task: str, user_input: str):
    start = time.perf_counter()
    try:
        output = run_agent(task, user_input)
        status = "success"
    except Exception as exc:
        output = f"ERROR: {type(exc).__name__}: {exc}"
        status = "failed"
    duration = time.perf_counter() - start
    record = make_record(task.strip().lower(), user_input, output, status, duration)
    append_log(record)
    print(f"Status: {status}")
    print(f"Output: {output}")
    print(f"Duration: {duration:.6f} seconds")
    print(f"Estimated tokens: input {record['input_tokens_est']} | output {record['output_tokens_est']}")
    print(f"Estimated cost: ${record['estimated_cost_usd']:.8f}")
    return status

def show_stats():
    stats = summarize_logs(read_logs())
    print("=== MONITOR SUMMARY ===")
    for key, value in stats.items():
        print(f"{key}: {value}")

def show_logs():
    records = read_logs()
    if not records:
        print("No logs found yet.")
        return
    print("=== RECENT RUNS ===")
    for r in records[-10:]:
        print(f"{r['timestamp']} | {r['task']} | {r['status']} | {r['duration_seconds']}s | cost ${r['estimated_cost_usd']:.8f}")

def main():
    parser = argparse.ArgumentParser(description="Agent 49 logging and cost monitor")
    sub = parser.add_subparsers(dest="command")
    run = sub.add_parser("run", help="Run an agent task")
    run.add_argument("--task", required=True)
    run.add_argument("--input", required=True)
    stats = sub.add_parser("stats", help="Show aggregated metrics")
    logs = sub.add_parser("logs", help="Show recent runs")
    # Backward-compatible default: if no subcommand, accept run args.
    parser.add_argument("--task", help=argparse.SUPPRESS)
    parser.add_argument("--input", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.command == "stats":
        show_stats()
    elif args.command == "logs":
        show_logs()
    elif args.command == "run":
        execute(args.task, args.input)
    elif args.task and args.input:
        execute(args.task, args.input)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
