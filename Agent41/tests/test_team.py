import unittest
from agents import WriterAgent, ReviewerAgent, WriterReviewerTeam

class TeamTests(unittest.TestCase):
    def test_writer_generates_sections(self):
        d = WriterAgent().write("test-driven development", "beginners")
        self.assertIn("# Test-driven development", d.text)
        self.assertIn("## Introduction", d.text)
        self.assertIn("## Conclusion", d.text)

    def test_empty_topic_rejected(self):
        with self.assertRaises(ValueError):
            WriterAgent().write(" ", "beginners")

    def test_reviewer_passes_structured_draft(self):
        draft = WriterAgent().write("Python", "students")
        review = ReviewerAgent().review(draft)
        self.assertEqual(review["score"], 100)
        self.assertTrue(all(review["checks"].values()))

    def test_reviewer_detects_missing_structure(self):
        from agents import Draft
        review = ReviewerAgent().review(Draft("X", "Y", "plain text"))
        self.assertEqual(review["score"], 0)
        self.assertEqual(len(review["suggestions"]), 7)

    def test_numbered_steps_detected_any_number(self):
        from agents import Draft
        draft = Draft("X", "Y", "## Steps\n2. Do this\n")
        review = ReviewerAgent().review(draft)
        self.assertTrue(review["checks"]["Has numbered action steps"])

    def test_numbered_step_not_detected_in_prose(self):
        from agents import Draft
        draft = Draft("X", "Y", "This sentence mentions 1. but is not a list item.")
        review = ReviewerAgent().review(draft)
        self.assertFalse(review["checks"]["Has numbered action steps"])

    def test_team_workflow(self):
        draft, review = WriterReviewerTeam().run("AI agents", "new learners")
        self.assertIn("AI agents", draft.text)
        self.assertEqual(review["score"], 100)

if __name__ == "__main__":
    unittest.main()
