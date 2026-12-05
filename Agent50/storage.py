import json
import os
from datetime import datetime, timezone

DATA_FILE = "assistant_data.json"
LOG_FILE = "assistant_logs.jsonl"

def load_data(path=DATA_FILE):
    if not os.path.exists(path): return {"notes": [], "checklists": []}
    try:
        with open(path, "r", encoding="utf-8") as f: data = json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        raise ValueError(f"Could not read assistant data file: {exc}") from exc
    if not isinstance(data, dict): raise ValueError("Assistant data file must contain a JSON object.")
    for key in ("notes", "checklists"):
        data.setdefault(key, [])
        if not isinstance(data[key], list): raise ValueError(f"Assistant data field '{key}' must be a list.")
    return data

def save_data(data, path=DATA_FILE):
    if not isinstance(data, dict) or not isinstance(data.get("notes"), list) or not isinstance(data.get("checklists"), list):
        raise ValueError("Data must contain notes and checklists lists.")
    with open(path, "w", encoding="utf-8") as f: json.dump(data, f, indent=2, ensure_ascii=False)

def append_log(record, path=LOG_FILE):
    if not isinstance(record, dict): raise ValueError("Log record must be a dictionary.")
    record = dict(record); record["timestamp"] = datetime.now(timezone.utc).isoformat()
    with open(path, "a", encoding="utf-8") as f: f.write(json.dumps(record, ensure_ascii=False) + "\n")

def read_logs(path=LOG_FILE):
    records = []
    if not os.path.exists(path): return records
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                parsed = json.loads(line)
                if isinstance(parsed, dict): records.append(parsed)
            except json.JSONDecodeError: continue
    return records
