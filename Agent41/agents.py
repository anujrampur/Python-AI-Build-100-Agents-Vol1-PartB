from dataclasses import dataclass
import re

@dataclass
class Draft:
    topic: str
    audience: str
    text: str

class WriterAgent:
    """Template-driven writer. No external model is called."""
    def write(self, topic: str, audience: str) -> Draft:
        topic = topic.strip()
        audience = audience.strip() or "general readers"
        if not topic:
            raise ValueError("Topic cannot be empty.")
        title = topic[:1].upper() + topic[1:]
        text = (
            f"# {title}\n\n"
            f"## Introduction\n"
            f"This short guide introduces **{topic}** for {audience}. "
            "It outlines why the subject matters and how readers can approach it.\n\n"
            f"## Key Ideas\n"
            f"- Understand the purpose of {topic}.\n"
            f"- Break the subject into manageable steps.\n"
            f"- Practice consistently and review what you learn.\n\n"
            f"## Practical Steps\n"
            f"1. Set one clear objective related to {topic}.\n"
            f"2. Work on a small, achievable activity.\n"
            f"3. Reflect on the result and decide the next step.\n\n"
            f"## Conclusion\n"
            f"Learning about {topic} is easier when ideas are organized, practice is regular, "
            "and progress is reviewed. Adapt these steps to your situation.\n"
        )
        return Draft(topic=topic, audience=audience, text=text)

class ReviewerAgent:
    """Checklist reviewer. Scores only presence of detectable structural elements."""
    CHECKS = {
        "Has a title": lambda s: s.lstrip().startswith("# "),
        "Has introduction": lambda s: "## Introduction" in s,
        "Has key ideas section": lambda s: "## Key Ideas" in s,
        "Has practical steps": lambda s: "## Practical Steps" in s,
        "Has conclusion": lambda s: "## Conclusion" in s,
        "Has numbered action steps": lambda s: bool(re.search(r"(?m)^\s*\d+\.\s+", s)),
        "Has bullet points": lambda s: "- " in s,
    }
    def review(self, draft: Draft) -> dict:
        results = {name: bool(check(draft.text)) for name, check in self.CHECKS.items()}
        passed = sum(results.values())
        total = len(results)
        score = round(passed * 100 / total)
        suggestions = [f"Add or improve: {name.lower()}." for name, ok in results.items() if not ok]
        if not suggestions:
            suggestions.append("Structure checklist passed. Review facts, tone, and specificity manually.")
        return {"checks": results, "score": score, "suggestions": suggestions}

class WriterReviewerTeam:
    def __init__(self):
        self.writer = WriterAgent()
        self.reviewer = ReviewerAgent()
    def run(self, topic: str, audience: str) -> tuple[Draft, dict]:
        draft = self.writer.write(topic, audience)
        review = self.reviewer.review(draft)
        return draft, review
