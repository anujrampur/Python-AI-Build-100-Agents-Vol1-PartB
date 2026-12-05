# Agent 41 — Writer + Reviewer Team

A simple multi-agent workflow: a Writer agent drafts a document, then a Reviewer agent checks it against a checklist and returns actionable feedback. This is a local prototype; the reviewer uses transparent heuristic checks, not a language model.

## Requirements
Python 3.10+. No third-party packages.

## Run
```bash
python main.py --topic "Why testing matters" --audience beginners --format markdown
```
Optional:
```bash
python main.py --topic "..." --audience "school teachers" --format text --output draft.txt
```

## Workflow
1. Writer creates a structured draft from the topic and audience.
2. Reviewer checks for title, introduction, key ideas, practical steps, conclusion, numbered steps, and bullet points. These are structural checks only; audience clarity and topic relevance are not scored.
3. The team prints review findings and a simple score.

## Output formats
`--format text` removes Markdown heading markers from the saved output. The `markdown` format preserves headings.

## Limitations
This is a deterministic template-based multi-agent demo. It doesn't use an LLM, browse the web, or fact-check claims. Review score reflects checklist coverage only—not quality or truth.
