import json
import math
import os
from datetime import datetime, timezone

LOG_FILE = "agent_runs.jsonl"
# Illustrative placeholder rates: USD per 1,000 estimated tokens.
INPUT_RATE_PER_1K = 0.001
OUTPUT_RATE_PER_1K = 0.002

def estimate_tokens(text: str) -> int:
    # Very rough demo heuristic; not a tokenizer.
    return max(1, (len(text) + 3) // 4) if text else 0

def estimate_cost(input_tokens: int, output_tokens: int) -> float:
    if not isinstance(input_tokens, int) or not isinstance(output_tokens, int):
        raise TypeError("token counts must be integers.")
    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("token counts cannot be negative.")
    return (input_tokens / 1000 * INPUT_RATE_PER_1K) + (output_tokens / 1000 * OUTPUT_RATE_PER_1K)

def append_log(record: dict, path: str = LOG_FILE) -> None:
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

def read_logs(path: str = LOG_FILE):
    records = []
    if not os.path.exists(path):
        return records
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                # Preserve operation: malformed entries are skipped.
                continue
            # A JSON line may be syntactically valid but not a run-record object.
            if isinstance(record, dict) and record.get("status") in {"success", "failed"}:
                records.append(record)
    return records

def _safe_number(value, cast, default=0):
    try:
        number = cast(value)
        if number < 0 or (isinstance(number, float) and not math.isfinite(number)):
            return default
        return number
    except (TypeError, ValueError, OverflowError):
        return default

def summarize_logs(records):
    # Defensive handling for malformed records passed directly or loaded from logs.
    valid_records = [r for r in records if isinstance(r, dict) and r.get("status") in {"success", "failed"}]
    total = len(valid_records)
    success = sum(1 for r in valid_records if r.get("status") == "success")
    failed = sum(1 for r in valid_records if r.get("status") == "failed")
    input_tokens = sum(_safe_number(r.get("input_tokens_est", 0), int) for r in valid_records)
    output_tokens = sum(_safe_number(r.get("output_tokens_est", 0), int) for r in valid_records)
    cost = sum(_safe_number(r.get("estimated_cost_usd", 0), float) for r in valid_records)
    duration = sum(_safe_number(r.get("duration_seconds", 0), float) for r in valid_records)
    return {
        "total_runs": total,
        "success": success,
        "failed": failed,
        "input_tokens_est": input_tokens,
        "output_tokens_est": output_tokens,
        "total_tokens_est": input_tokens + output_tokens,
        "estimated_cost_usd": round(cost, 8),
        "total_duration_seconds": round(duration, 4),
        "average_duration_seconds": round(duration / total, 4) if total else 0.0,
    }

def make_record(task: str, user_input: str, output: str, status: str, duration: float):
    if status not in {"success", "failed"}:
        raise ValueError("status must be 'success' or 'failed'.")
    if not isinstance(task, str) or not task.strip():
        raise ValueError("task must be a non-empty string.")
    if not isinstance(user_input, str) or not isinstance(output, str):
        raise TypeError("user_input and output must be strings.")
    duration = _safe_number(duration, float, default=None)
    if duration is None:
        raise ValueError("duration must be a non-negative number.")
    task = task.strip().lower()
    in_tokens = estimate_tokens(user_input)
    out_tokens = estimate_tokens(output)
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "task": task,
        "status": status,
        "input_tokens_est": in_tokens,
        "output_tokens_est": out_tokens,
        "estimated_cost_usd": round(estimate_cost(in_tokens, out_tokens), 8),
        "duration_seconds": round(duration, 4),
    }
