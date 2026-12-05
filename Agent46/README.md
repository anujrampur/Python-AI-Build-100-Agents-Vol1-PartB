# Agent 46 — Guardrails & Human Approval Agent

A safe, small workflow that detects risky intent, proposes an action, and requires explicit approval before performing one of a few allowlisted actions.

## Requirements
Python 3.10+; standard library only.

## Run
```bash
python main.py --request "Create a project checklist for my website launch"
python main.py --request "Delete all files in the project folder"
python main.py --request "Send this email to the client"
```

## Policy
- Allowed automatically: generate a preview/checklist text (no external side effects).
- Restricted: deleting files, sending messages, purchases, account changes. This demo never performs them; it marks approval as required and blocks execution. The `--approve` flag only records approval for review and does not enable execution.
- Unknown intents are treated as requiring human review.

## Safety
This is an educational, keyword-based guardrails demo. Whole-word/phrase matching reduces some substring false positives, but it is not semantic analysis and can still miss or misclassify intent. The approval flag does not execute or unlock restricted actions. Never rely on keywords alone for production safety.
