from dataclasses import dataclass
import re

@dataclass
class CriterionResult:
    criterion: str
    passed: bool
    evidence: str

def evaluate_draft(draft: str, criteria: list[str]) -> list[CriterionResult]:
    if not draft.strip():
        raise ValueError("Draft cannot be empty.")
    if not criteria:
        raise ValueError("At least one criterion is required.")
    # Normalize whitespace so a phrase can match across line breaks or repeated spaces.
    normalized = re.sub(r"\s+", " ", draft).casefold().strip()
    results = []
    for criterion in criteria:
        key = re.sub(r"\s+", " ", criterion).casefold().strip()
        if not key:
            raise ValueError("Criteria cannot be blank.")
        # Avoid substring false positives such as "API" matching "rapid".
        escaped = re.escape(key)
        left = r"\b" if key[0].isalnum() else ""
        right = r"\b" if key[-1].isalnum() else ""
        passed = re.search(left + escaped + right, normalized) is not None
        results.append(CriterionResult(
            criterion=criterion,
            passed=passed,
            evidence=f"Phrase '{criterion}' {'found' if passed else 'not found'} in draft."
        ))
    return results

def score_results(results: list[CriterionResult]) -> int:
    if not results:
        return 0
    return round(sum(r.passed for r in results) * 100 / len(results))

def reflection(results: list[CriterionResult]) -> str:
    missing = [r.criterion for r in results if not r.passed]
    if not missing:
        return "All checklist phrases were detected. Still review factual correctness and clarity."
    return "Missing criteria: " + ", ".join(missing) + ". Add or address them, then evaluate again."

def render_report(results: list[CriterionResult]) -> str:
    lines = ["SELF-REFLECTION / CRITIC REPORT", "=" * 32]
    for r in results:
        label = "PASS" if r.passed else "NEEDS REVIEW"
        lines.append(f"[{label}] {r.criterion} — {r.evidence}")
    lines.append(f"Score: {score_results(results)}%")
    lines.append(reflection(results))
    lines.append("Note: phrase matching checks presence, not meaning or truth.")
    return "\n".join(lines) + "\n"
