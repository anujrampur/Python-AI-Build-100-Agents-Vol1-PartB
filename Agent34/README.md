# Agent 34 — Code Generator + Safe Runner

## Story
A learner asks an AI to write a small Python utility. Generated code can be helpful, but executing it without review is risky. This demo generates a simple program from a limited set of templates and runs it in a child process with a timeout, only after explicit opt-in.

## Interactive challenge
You want a program that converts Celsius to Fahrenheit. What inputs would you test? Try 0°C, 100°C, and a negative temperature. What should the output be?

## Safety boundaries
This is a local educational demo, **not a security sandbox**. It uses a subprocess and timeout, but generated code can still access the machine and files under the current user's permissions. It does not provide OS-level isolation. Only run code you understand and trust. Do not use this tool for untrusted code.

## Features
- Generates code from allowlisted templates (no free-form LLM code generation in this MVP).
- Preview the generated source.
- Execute only with `--run` opt-in.
- Uses a configurable timeout (default: 15 seconds) and captures stdout/stderr.
- Reports missing script files clearly and validates that timeouts are positive.

## Setup
Python 3.10+
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run
Preview:
```bash
python main.py calculator
```
Execute the generated code:
```bash
python main.py calculator --run
```
Supported template: `calculator`, which creates a simple add/subtract/multiply/divide calculator.
