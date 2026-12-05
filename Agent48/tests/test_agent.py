import unittest
from agent import process_task


class DashboardAgentTests(unittest.TestCase):
    def test_summary(self):
        self.assertIn("Summary request", process_task("hi", "summarize"))

    def test_plan(self):
        self.assertIn("Planning request", process_task("build a site", "plan"))

    def test_explain(self):
        self.assertIn("Explanation request", process_task("AI", "explain"))

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            process_task(" ", "plan")

    def test_unknown_task(self):
        with self.assertRaises(ValueError):
            process_task("hello", "unknown")

    def test_trim_whitespace(self):
        self.assertEqual(process_task(" hi ", "summarize"), "Summary request received: hi")

    def test_task_trim_and_case_normalization(self):
        self.assertEqual(process_task("hi", " SUMMARIZE "), "Summary request received: hi")

    def test_non_string_message_rejected(self):
        with self.assertRaisesRegex(ValueError, "Message must be a string"):
            process_task(None, "plan")

    def test_non_string_task_rejected(self):
        with self.assertRaisesRegex(ValueError, "Task must be a string"):
            process_task("hi", None)

    def test_empty_task_rejected(self):
        with self.assertRaises(ValueError):
            process_task("hi", " ")


if __name__ == "__main__":
    unittest.main()
