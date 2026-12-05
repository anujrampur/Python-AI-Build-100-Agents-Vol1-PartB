from dataclasses import dataclass

@dataclass
class ResearchBrief:
    topic: str
    notes: list[str]
    audience: str

@dataclass
class Article:
    topic: str
    text: str

class ResearcherAgent:
    def research(self, topic: str, raw_notes: str, audience: str) -> ResearchBrief:
        topic = topic.strip()
        if not topic:
            raise ValueError("Topic cannot be empty.")
        notes = [line.strip().lstrip(" -•").strip() for line in raw_notes.splitlines() if line.strip()]
        if not notes:
            raise ValueError("Provide at least one research note.")
        return ResearchBrief(topic=topic, notes=notes, audience=audience.strip() or "general readers")

class WriterAgent:
    def write(self, brief: ResearchBrief) -> Article:
        bullets = "\n".join(f"- {note}" for note in brief.notes)
        text = (
            f"# {brief.topic}\n\n"
            f"## Introduction\n"
            f"This article presents a note-based overview of **{brief.topic}** for {brief.audience}. "
            "The points below are drawn from the supplied research notes and have not been independently verified.\n\n"
            f"## Research Highlights\n{bullets}\n\n"
            f"## Practical Considerations\n"
            "Use the research highlights as a starting point. Check sources, compare evidence, "
            "and consider how the findings apply to the intended context.\n\n"
            f"## Conclusion\n"
            f"The supplied notes offer an initial basis for understanding {brief.topic}. "
            "Further source verification may be needed before publication.\n"
        )
        return Article(topic=brief.topic, text=text)

class EditorAgent:
    REQUIRED = ["## Introduction", "## Research Highlights", "## Practical Considerations", "## Conclusion"]
    def edit(self, article: Article) -> tuple[Article, list[str]]:
        text = article.text.strip()
        changes = []
        if not text.startswith(f"# {article.topic}\n"):
            text = f"# {article.topic}\n\n" + text
            changes.append("Added or corrected the title.")
        existing_headings = set(text.splitlines())
        for heading in self.REQUIRED:
            if heading not in existing_headings:
                text += f"\n\n{heading}\n\n[Section needs content review.]"
                changes.append(f"Added missing section placeholder: {heading[3:] }.")
                existing_headings.add(heading)
        while "\n\n\n" in text:
            text = text.replace("\n\n\n", "\n\n")
            changes.append("Reduced repeated blank lines.")
        if not changes:
            changes.append("No structural edits required.")
        return Article(topic=article.topic, text=text + "\n"), changes

class ResearchWriterEditorTeam:
    def __init__(self):
        self.researcher = ResearcherAgent()
        self.writer = WriterAgent()
        self.editor = EditorAgent()
    def run(self, topic: str, notes: str, audience: str):
        brief = self.researcher.research(topic, notes, audience)
        first_draft = self.writer.write(brief)
        final_article, edit_log = self.editor.edit(first_draft)
        return brief, first_draft, final_article, edit_log
