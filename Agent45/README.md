# Agent 45 — Customer Support Team

A deterministic support-routing demo with specialized agents:
- Triage Agent classifies an issue as billing, technical, or general.
- Billing Worker prepares a billing-specific response template.
- Technical Worker prepares a troubleshooting response template.
- Manager combines the ticket, classification, and response.

## Requirements
Python 3.10+; standard library only.

## Run
```bash
python main.py --message "I was charged twice on my subscription"
python main.py --message "My app crashes when I open settings"
python main.py --message "I want to know your service hours"
```

## Safety
The demo does not access accounts, issue refunds, reset passwords, or perform changes. It only produces suggested responses. Heuristic classification may be wrong; verify before sending.
