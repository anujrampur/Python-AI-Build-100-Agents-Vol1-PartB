# Agent 49 — Logging & Cost Monitor

A local monitoring utility for tracking deterministic agent runs, outcomes, elapsed time, rough token estimates, and illustrative costs. It does not measure actual LLM usage.

## Run a task

```bash
python main.py run --task summarize --input "Hello monitor"
python main.py run --task plan --input "Build a dashboard"
python main.py run --task fail --input "Trigger example failure"
```

Backward-compatible run syntax is also supported:

```bash
python main.py --task summarize --input "Hello monitor"
```

## View monitoring data

```bash
python main.py stats
python main.py logs
```

## Tests

```bash
python -m unittest discover -v
python -m compileall .
```

## Notes and limitations

- Logs append to `agent_runs.jsonl` in the current working directory.
- Token counts are rough character-based estimates, not tokenizer counts.
- Cost is calculated from illustrative placeholder rates configured in `monitor.py`, not current vendor pricing.
- The demo agent is deterministic and makes no API calls.
- Invalid JSON lines and non-record entries are skipped while reading logs.
- Log records do not include the user's input text or agent output; only metrics and task/status are recorded.
