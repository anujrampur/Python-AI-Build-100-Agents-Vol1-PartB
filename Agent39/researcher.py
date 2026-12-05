from pathlib import Path
import re

def parse_sources(raw_text: str) -> list[dict]:
    # Remove UTF-8 BOM if present
    raw_text = raw_text.lstrip("\ufeff")

    blocks = [block.strip() for block in re.split(r"(?m)^\s*---\s*$", raw_text) if block.strip()]
    sources = []

    for i, block in enumerate(blocks, 1):
        title = "Untitled Source"
        url = ""
        notes = []
        in_notes = False

        for line in block.splitlines():
            stripped = line.strip().lstrip("\ufeff")

            # Once Notes begins, all remaining lines are notes
            if in_notes:
                notes.append(line.rstrip())
                continue

            if stripped.lower().startswith("title:"):
                title = stripped.split(":", 1)[1].strip() or title

            elif stripped.lower().startswith("url:"):
                url = stripped.split(":", 1)[1].strip()

            elif stripped.lower().startswith("notes:"):
                notes.append(stripped.split(":", 1)[1].strip())
                in_notes = True

        sources.append({
            "id": i,
            "title": title,
            "url": url,
            "notes": "\n".join(notes).strip()
        })

    return sources

def build_report(question: str, sources: list[dict]) -> str:
    if not question.strip():
        raise ValueError("Research question cannot be empty.")
    lines = [
        "# Deep Research Report",
        "",
        f"**Research question:** {question.strip()}",
        "",
        "## Sources and notes",
        ""
    ]
    if not sources:
        lines.append("No source notes were supplied.")
    for source in sources:
        lines += [
            f"### Source {source['id']}: {source['title']}",
            "",
            f"**URL:** {source['url'] or 'Not provided'}",
            "",
            source["notes"] or "No notes recorded.",
            ""
        ]
    lines += [
        "## Preliminary synthesis",
        "",
        "Review the notes above to identify common findings, differences, and unresolved questions. This prototype does not synthesize or independently verify claims.",
        "",
        "## Limitations and next steps",
        "",
        "- Verify each source against its original publication.",
        "- Distinguish source claims from your interpretation.",
        "- Compare conflicting evidence instead of silently resolving it.",
        "- Check publication dates, methodology, and credibility.",
        ""
    ]
    return "\n".join(lines)

def read_sources(path: Path) -> list[dict]:
    if not path.exists():
        raise FileNotFoundError(f"Source notes file not found: {path}")
    return parse_sources(path.read_text(encoding="utf-8"))

def save_report(report: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")
