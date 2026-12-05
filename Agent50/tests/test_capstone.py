import os
import tempfile
import unittest


class CapstoneTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = os.getcwd()
        os.chdir(self.tmp.name)

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()

    def test_safe_calculator_precedence_and_unary(self):
        from safe_tools import safe_calculate
        self.assertEqual(safe_calculate("2 + 3 * 4"), 14)
        self.assertEqual(safe_calculate("-3 + 5"), 2)

    def test_calculator_rejects_code(self):
        from safe_tools import safe_calculate
        with self.assertRaises(ValueError):
            safe_calculate("__import__('os').system('echo unsafe')")

    def test_calculator_rejects_nonfinite_and_large_values(self):
        from safe_tools import safe_calculate
        with self.assertRaises(ValueError):
            safe_calculate("1e999")
        with self.assertRaises(ValueError):
            safe_calculate("10 ** 11")

    def test_calculator_input_validation(self):
        from safe_tools import safe_calculate
        with self.assertRaises(ValueError):
            safe_calculate(12)
        with self.assertRaises(ValueError):
            safe_calculate("   ")

    def test_note_saved_and_note_prefix_precedes_restricted_keywords(self):
        from assistant_core import handle_request
        r = handle_request("Remember: buy milk")
        self.assertEqual(r["intent"], "note")
        from storage import load_data
        self.assertEqual(load_data()["notes"], ["buy milk"])

    def test_empty_note_not_saved(self):
        from assistant_core import handle_request
        from storage import load_data
        r = handle_request("Remember:")
        self.assertEqual(r["status"], "error")
        self.assertEqual(load_data()["notes"], [])

    def test_checklist_created_with_topic(self):
        from assistant_core import handle_request
        r = handle_request("Create checklist for book launch")
        self.assertEqual(r["intent"], "checklist")
        self.assertIn("book launch", r["items"][0])
        self.assertGreaterEqual(len(r["items"]), 3)

    def test_restricted_action_blocked(self):
        from assistant_core import handle_request
        r = handle_request("Delete my notes")
        self.assertEqual(r["status"], "approval_required")

    def test_restricted_classifier_whole_word(self):
        from assistant_core import classify
        self.assertEqual(classify("I purchased a book"), "general")
        self.assertEqual(classify("Please transfer funds"), "restricted")

    def test_general_fallback(self):
        from assistant_core import handle_request
        r = handle_request("Hello assistant")
        self.assertEqual(r["intent"], "general")

    def test_invalid_request_types_and_blank_request(self):
        from assistant_core import handle_request, classify
        with self.assertRaises(TypeError):
            classify(None)
        with self.assertRaises(TypeError):
            handle_request(None)
        with self.assertRaises(ValueError):
            handle_request("   ")

    def test_logging_stats_counts_completed_restricted_and_errors(self):
        from assistant_core import handle_request, get_stats
        handle_request("Hello")
        handle_request("Delete a file")
        handle_request("Remember:")
        stats = get_stats()
        self.assertEqual(stats["runs"], 3)
        self.assertEqual(stats["completed"], 1)
        self.assertEqual(stats["restricted"], 1)
        self.assertEqual(stats["errors"], 1)

    def test_storage_schema_rejects_invalid_json_root(self):
        from storage import load_data
        with open("assistant_data.json", "w", encoding="utf-8") as f:
            f.write("[]")
        with self.assertRaises(ValueError):
            load_data()

    def test_read_logs_skips_malformed_and_nonobject_json(self):
        from storage import read_logs
        with open("assistant_logs.jsonl", "w", encoding="utf-8") as f:
            f.write('{"status":"completed"}\nnot json\n[]\n')
        self.assertEqual(read_logs(), [{"status": "completed"}])

    def test_api_rejects_blank_request(self):
        from fastapi.testclient import TestClient
        from api import app
        response = TestClient(app).post("/assistant", json={"request": "   "})
        self.assertEqual(response.status_code, 422)

    def test_api_endpoint_returns_agent_result(self):
        from fastapi.testclient import TestClient
        from api import app
        response = TestClient(app).post("/assistant", json={"request": "Hello API"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["intent"], "general")


if __name__ == "__main__":
    unittest.main()
