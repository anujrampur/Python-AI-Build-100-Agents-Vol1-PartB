# Agent 44 — Debate Agents

Two structured agents produce opposing arguments about a topic. A Judge agent evaluates both argument sets using a transparent checklist and returns checklist coverage, a synthesis, and a label.

This is a **rule-based educational demo**, not genuine reasoning, browsing, or fact-checking. The arguments are template-generated and the judge checks structural keyword coverage. The `balanced` label means checklist coverage reached the threshold; it does not mean the positions are objectively balanced or equally supported.

## Requirements
Python 3.10+, standard library only.

## Run
```bash
python main.py --topic "Should schools use AI tutors?" --position-a "AI tutors should be used" --position-b "AI tutors should not replace teachers"
```

## Output
- Argument A and B, with topic references
- Judge checklist and score
- Neutral synthesis
- Label: `balanced`, `needs-more-evidence`, or `one-sided` (coverage-based heuristic)

## Tests
Run from the Agent 44 directory:
```bash
python -m unittest discover -v
```

## Limitations
This prototype does not browse or validate facts, evaluate argument strength, or determine which side is correct. Its checklist score is not a measure of debate balance or truth.
