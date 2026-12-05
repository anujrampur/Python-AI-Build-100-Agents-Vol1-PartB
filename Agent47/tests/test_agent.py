import unittest
from agent import process_task


class AgentLogicTests(unittest.TestCase):
    def test_summarize(self):
        self.assertEqual(process_task("hello", "summarize"), "Summary request received: hello")

    def test_plan(self):
        self.assertIn("Planning request", process_task("build a website", "plan"))

    def test_explain(self):
        self.assertIn("Explanation request", process_task("AI", "explain"))

    def test_trim_message(self):
        self.assertEqual(process_task("  hello  ", "summarize"), "Summary request received: hello")

    def test_invalid_task(self):
        with self.assertRaises(ValueError):
            process_task("hello", "unknown")

    def test_case_insensitive_and_trimmed_task(self):
        self.assertIn("Summary", process_task("hi", " SUMMARIZE "))

    def test_blank_message_rejected(self):
        with self.assertRaises(ValueError):
            process_task("   ", "summarize")

    def test_non_string_message_rejected(self):
        with self.assertRaises(ValueError):
            process_task(None, "summarize")

    def test_non_string_task_rejected(self):
        with self.assertRaises(ValueError):
            process_task("hello", None)


if __name__ == "__main__":
    unittest.main()
