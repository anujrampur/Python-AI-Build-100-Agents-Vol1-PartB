# Agent 39 — Deep Research Agent (Local Evidence Organizer)

## Story
A learner wants to research a topic, but needs a repeatable way to collect notes, compare evidence, and produce a structured report instead of mixing facts and guesses.

## Challenge
When two sources disagree, should the agent silently choose one? No: record both and flag the conflict for review.

## What this prototype does
- Takes a research question and a local text file containing source notes.
- Splits notes into source blocks separated by `---`.
- Captures title, source URL (optional), and notes.
- Produces a report with question, sources, extracted note text, and research limitations.
- No web access and no LLM: it organizes evidence supplied by the researcher.
- Includes a simple conflict-review reminder; it does not automatically decide which source is correct.

## Input format
Create `sources.txt` with blocks:
```
Title: Example Source One
URL: https://example.com/article
Notes: This source states the first claim.

---
Title: Example Source Two
URL: https://example.org/report
Notes: This source describes a different finding.
```

## Run
Python 3.10+; no external dependencies.
```bash
python main.py "What do the sources say about this topic?" --input sources.txt --output research_report.md
```

## Limitations
This is an evidence-organizing prototype, not a web-searching researcher. It does not independently verify sources, infer citation credibility, or resolve disagreements. Check original sources and record notes accurately.

## Safety and error handling
- A missing source-notes file now raises a clear `FileNotFoundError` rather than silently producing an empty-evidence report.
- The CLI refuses to use the same path for input and output, preventing accidental overwriting of source notes.
- The CLI displays file-related errors through argparse's readable error message.
