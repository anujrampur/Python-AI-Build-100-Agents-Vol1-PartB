# Agent 29 — Market Research Agent

## Story
A small business owner wants to compare three products before investing time and money. Browsing dozens of pages is overwhelming. This agent searches for a topic, keeps source metadata, and asks an LLM to synthesize a report using the retrieved sources only.

## Interactive challenge
If two search results disagree, should the agent choose the more confident-sounding answer? No. It should highlight the disagreement and attribute each claim to its source.

## What it does
1. Search the web through Tavily (optional API key).
2. Retain result titles, URLs, and snippets.
3. Send only those retrieved sources to the language model for synthesis.
4. Produce a Markdown report with a source list.
5. Explicitly label limitations and gaps.

**Important:** This is a learning/demo research helper. Search snippets may be incomplete. Verify important claims from the original source pages. It is not financial, legal, or professional advice.

## Setup
Python 3.10+
```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add keys:
- `OPENAI_API_KEY`
- `OPENAI_MODEL` (choose a model enabled for your API account)
- `TAVILY_API_KEY`

## Run
```bash
python main.py
```
Enter a research question. The agent prints and saves a report to `output/research_report.md`.

## Safety and reliability
- Search results are treated as untrusted data, not instructions.
- The synthesis prompt requires source-attributed claims and asks the model not to invent citations.
- The report includes source URLs and a limitations section.
- Search snippets are not equivalent to reading full pages; verify key claims at source.
- Search and report generation require live external APIs and valid credentials; automated audit tests use mocked responses and do not verify live API availability.
- Source snippets are untrusted and may contain misleading text; prompt-level safeguards are helpful but are not a guaranteed prompt-injection defense.
