from pathlib import Path
import ast
import re
import json
from dataclasses import asdict, dataclass

@dataclass
class Finding:
    severity: str
    line: int
    category: str
    message: str
    suggestion: str

def review_source(source: str, filename: str = "<source>") -> list[Finding]:
    findings: list[Finding] = []

    # Syntax check
    try:
        ast.parse(source, filename=filename)
    except SyntaxError as exc:
        findings.append(Finding(
            "ERROR", exc.lineno or 1, "syntax",
            f"Syntax error: {exc.msg}",
            "Fix the syntax error and run the file or tests again."
        ))
        return findings

    lines = source.splitlines()

    # Heuristic check: division by length can fail for empty collections.
    for i, line in enumerate(lines, start=1):
        if re.search(r"/\s*len\s*\(", line):
            findings.append(Finding(
                "WARNING", i, "edge_case",
                "Division by len(...) may fail when the collection is empty.",
                "Handle the empty case explicitly or raise a clear ValueError."
            ))

    # Heuristic check: string concatenation in SQL-looking statements.
    for i, line in enumerate(lines, start=1):
        if re.search(r"(SELECT|INSERT|UPDATE|DELETE).*(\+\s*[A-Za-z_])", line, re.IGNORECASE):
            findings.append(Finding(
                "HIGH", i, "security",
                "SQL text may be assembled with string concatenation, which can allow injection.",
                "Use parameterized SQL queries instead of concatenating user input."
            ))

    # Heuristic check: hard-coded credential-like assignment.
    for i, line in enumerate(lines, start=1):
        if re.search(r"(?i)(password|api_key|secret|token)\s*=\s*['\"][^'\"]{4,}['\"]", line):
            findings.append(Finding(
                "HIGH", i, "secret",
                "Possible hard-coded secret or credential detected.",
                "Move secrets to environment variables or a secrets manager; rotate exposed credentials."
            ))

    # Heuristic check: TODO / FIXME markers
    for i, line in enumerate(lines, start=1):
        if re.search(r"\b(TODO|FIXME)\b", line):
            findings.append(Finding(
                "INFO", i, "maintainability",
                "Unresolved TODO/FIXME marker.",
                "Resolve it or create a tracked issue with clear ownership."
            ))

    return findings

def review_file(path: Path) -> dict:
    source = path.read_text(encoding="utf-8")
    findings = review_source(source, str(path))
    result = {
        "file": str(path),
        "finding_count": len(findings),
        "findings": [asdict(item) for item in findings],
    }
    return result

def write_outputs(result: dict, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "review.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    lines = [
        "# Code Review Report", "",
        f"**File reviewed:** {result['file']}",
        f"**Findings:** {result['finding_count']}", "",
        "## Findings", ""
    ]
    if not result["findings"]:
        lines.append("No heuristic findings were detected.")
    else:
        for item in result["findings"]:
            lines.extend([
                f"### {item['severity']} — Line {item['line']}: {item['category']}",
                item["message"], "",
                f"**Suggestion:** {item['suggestion']}", 
            ])
    (output_dir / "review.md").write_text("\n".join(lines), encoding="utf-8")
