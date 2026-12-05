# Agent 38 — Self-Reflection / Critic Agent

## Story
An AI assistant drafts an answer, but how can it check whether the draft meets requirements before returning it? This small agent scores a draft against explicit criteria and reports gaps.

## Challenge
A draft says, "The project works." The request asked for setup instructions, tests, and limitations. What is missing?

## Features
- Scores a draft against user-provided criteria using case-insensitive phrase checks with normalized whitespace and word-boundary protection.
- Shows PASS/NEEDS REVIEW per criterion.
- Computes an overall percentage.
- Provides a reflection summary and revision suggestions.
- No external APIs; deterministic, explainable prototype.

## Run
Python 3.10+; no external packages.
```bash
python main.py
python main.py --draft "This tool supports setup instructions and tests." --criteria setup tests limitations
```

## Limitations
Phrase matching cannot determine true correctness or deep semantic quality. Treat this as a checklist aid, not an intelligent evaluator. The sample intentionally uses keyword-based scoring.
