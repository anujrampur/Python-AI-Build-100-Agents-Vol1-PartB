import unittest
from agents import ResearcherAgent, WriterAgent, EditorAgent, ResearchWriterEditorTeam, Article

class Agent42Tests(unittest.TestCase):
    def test_researcher_splits_notes(self):
        brief = ResearcherAgent().research("Topic", "First note\n- Second note", "readers")
        self.assertEqual(brief.notes, ["First note", "Second note"])

    def test_researcher_requires_topic(self):
        with self.assertRaises(ValueError):
            ResearcherAgent().research(" ", "note", "audience")

    def test_researcher_requires_notes(self):
        with self.assertRaises(ValueError):
            ResearcherAgent().research("Topic", "  ", "audience")

    def test_writer_uses_notes_in_draft(self):
        brief = ResearcherAgent().research("Topic", "A key fact", "learners")
        article = WriterAgent().write(brief)
        self.assertIn("A key fact", article.text)
        self.assertIn("Research Highlights", article.text)

    def test_editor_reports_no_structural_changes(self):
        article = WriterAgent().write(ResearcherAgent().research("Topic", "Note", "readers"))
        edited, log = EditorAgent().edit(article)
        self.assertIn("No structural edits required.", log)
        self.assertEqual(edited.text, article.text.strip() + "\n")

    def test_editor_adds_missing_heading(self):
        edited, log = EditorAgent().edit(Article("Topic", "Body without title"))
        self.assertTrue(edited.text.startswith("# Topic"))
        self.assertGreaterEqual(len(log), 1)
        for h in EditorAgent.REQUIRED:
            self.assertIn(h, edited.text)

    def test_editor_detects_heading_mentions_not_actual_heading(self):
        article = Article("Topic", "Body mentions ## Conclusion but is not a heading.")
        edited, log = EditorAgent().edit(article)
        self.assertIn("\n## Conclusion\n", edited.text)
        self.assertIn("Added missing section placeholder: Conclusion.", log)

    def test_editor_corrects_mismatched_title(self):
        article = Article("Expected Topic", "# Wrong Topic\n\nBody")
        edited, log = EditorAgent().edit(article)
        self.assertTrue(edited.text.startswith("# Expected Topic\n"))
        self.assertIn("Added or corrected the title.", log)

    def test_full_pipeline(self):
        brief, draft, final, log = ResearchWriterEditorTeam().run(
            "Renewable energy", "Solar panels may reduce electricity purchases.\nMaintenance needs planning.",
            "school leaders"
        )
        self.assertIn("Solar panels may reduce electricity purchases.", final.text)
        self.assertIn("## Conclusion", final.text)
        self.assertTrue(log)

if __name__ == "__main__":
    unittest.main()
