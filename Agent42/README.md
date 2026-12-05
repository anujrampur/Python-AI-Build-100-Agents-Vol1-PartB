# Agent 42 — Researcher + Writer + Editor Team

A local deterministic workflow that organizes user-provided research notes, drafts an article, and performs a limited structural edit pass.

## Requirements
- Python 3.10+
- No external packages

## Run
```bash
python main.py --topic "Solar energy in schools" --notes "Solar panels can reduce purchased electricity.\nInstallation costs and maintenance matter." --audience "school administrators"
```

Save the final article:
```bash
python main.py --topic "Solar energy in schools" --notes "Your source notes here" --audience "school administrators" --output article.md
```

## Pipeline stages
1. **Researcher:** trims and organizes supplied notes into a brief. It does not search or verify sources.
2. **Writer:** creates a draft with a fixed structure and includes the supplied notes.
3. **Editor:** ensures the expected title and section headings exist, adds review placeholders for missing sections, and reduces repeated blank lines. It does not fact-check or rewrite prose.

## Limitations
This is a deterministic prototype. It uses no LLM, web search, independent fact-checking, or source credibility evaluation. Supplied notes are treated as unverified input. The editor is a structural checklist, not a quality or accuracy evaluator.

## Tests
Run the test suite from the project folder:
```bash
python -m unittest discover -v
```
