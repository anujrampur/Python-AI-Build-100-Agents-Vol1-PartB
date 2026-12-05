import unittest
from critic import evaluate_draft, score_results, reflection, render_report

class CriticTests(unittest.TestCase):
    def test_all_criteria_match(self):
        results = evaluate_draft("Setup and tests included", ["setup", "tests"])
        self.assertEqual(score_results(results), 100)

    def test_partial_score(self):
        results = evaluate_draft("Tests are included", ["tests", "limitations"])
        self.assertEqual(score_results(results), 50)

    def test_no_matches_score_zero(self):
        results = evaluate_draft("Hello world", ["API", "security"])
        self.assertEqual(score_results(results), 0)

    def test_empty_draft_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_draft(" ", ["criterion"])

    def test_no_criteria_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_draft("A draft", [])

    def test_blank_criterion_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_draft("A draft", ["  "])

    def test_whitespace_normalized_phrase_matching(self):
        results = evaluate_draft("Setup\n  instructions are included", ["setup instructions"])
        self.assertTrue(results[0].passed)

    def test_word_boundary_prevents_substring_false_positive(self):
        results = evaluate_draft("We need a rapid response", ["API"])
        self.assertFalse(results[0].passed)

    def test_phrase_matches_case_insensitively(self):
        results = evaluate_draft("TESTS are included", ["tests"])
        self.assertTrue(results[0].passed)

    def test_reflection_identifies_missing(self):
        results = evaluate_draft("Setup is done", ["setup", "tests"])
        self.assertIn("tests", reflection(results))

    def test_report_contains_status_and_score(self):
        results = evaluate_draft("setup tests", ["setup", "tests"])
        report = render_report(results)
        self.assertIn("[PASS]", report)
        self.assertIn("Score: 100%", report)

if __name__ == "__main__":
    unittest.main()
