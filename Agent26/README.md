# Agent 26 — SQL Agent (Natural Language to Query)

A beginner-friendly demo that converts natural-language questions into read-only SQLite queries. Uses fictional school data.

## Setup
1. Python 3.10+ recommended.
2. `python -m venv .venv`
3. Activate the environment.
4. `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill in your API key and an API model available to your account.
6. Run `python create_database.py`
7. Run `python main.py`

## Offline tests
Run `python -m unittest -v`. Tests do not call the AI API.

## Safety notes
The demo rejects multi-statement and non-SELECT/WITH queries, opens SQLite read-only, enables query-only mode, and uses an SQLite authorizer. These safeguards are educational and not a complete production security solution. Production deployments also need query timeouts, stronger parsing/validation, sensitive-column controls, logging, rate limits, and adversarial testing.
