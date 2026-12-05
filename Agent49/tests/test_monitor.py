import os
import tempfile
import unittest
from monitor import estimate_tokens, estimate_cost, append_log, read_logs, summarize_logs, make_record

class MonitorTests(unittest.TestCase):
    def test_token_estimate_empty(self):
        self.assertEqual(estimate_tokens(""), 0)
    def test_token_estimate_nonempty(self):
        self.assertEqual(estimate_tokens("abcd"), 1)
    def test_cost_calculation(self):
        self.assertAlmostEqual(estimate_cost(1000, 1000), 0.003)
    def test_append_and_read_log(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "log.jsonl")
            record = make_record("plan", "input", "output", "success", 0.1)
            append_log(record, path)
            self.assertEqual(len(read_logs(path)), 1)
    def test_stats(self):
        records = [
            {"status":"success","input_tokens_est":10,"output_tokens_est":20,"estimated_cost_usd":0.001,"duration_seconds":0.2},
            {"status":"failed","input_tokens_est":5,"output_tokens_est":0,"estimated_cost_usd":0.0001,"duration_seconds":0.1},
        ]
        s = summarize_logs(records)
        self.assertEqual(s["total_runs"], 2)
        self.assertEqual(s["success"], 1)
        self.assertEqual(s["failed"], 1)
        self.assertEqual(s["total_tokens_est"], 35)
        self.assertAlmostEqual(s["average_duration_seconds"], 0.15)
    def test_malformed_json_skipped(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "log.jsonl")
            with open(path,"w",encoding="utf-8") as f:
                f.write("{bad json\\n")
            self.assertEqual(read_logs(path), [])
    def test_record_status(self):
        r = make_record("explain","abc","xyz","success",0.25)
        self.assertEqual(r["status"], "success")
        self.assertIn("estimated_cost_usd", r)

    def test_read_logs_skips_valid_json_non_record_entries(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "log.jsonl")
            with open(path, "w", encoding="utf-8") as f:
                f.write('[1, 2]\n')
                f.write('{"message": "not a run record"}\n')
                f.write('{"status": "success", "input_tokens_est": 1}\n')
            self.assertEqual(len(read_logs(path)), 1)

    def test_summary_ignores_invalid_numeric_values_and_non_dicts(self):
        stats = summarize_logs([
            {"status": "success", "input_tokens_est": "bad", "output_tokens_est": 4,
             "estimated_cost_usd": float("nan"), "duration_seconds": -2},
            ["not", "a", "record"],
            {"status": "unknown", "input_tokens_est": 100},
        ])
        self.assertEqual(stats["total_runs"], 1)
        self.assertEqual(stats["input_tokens_est"], 0)
        self.assertEqual(stats["output_tokens_est"], 4)
        self.assertEqual(stats["estimated_cost_usd"], 0.0)
        self.assertEqual(stats["total_duration_seconds"], 0.0)

    def test_make_record_normalizes_task(self):
        record = make_record(" PLAN ", "input", "output", "success", 0.1)
        self.assertEqual(record["task"], "plan")

    def test_make_record_rejects_invalid_status(self):
        with self.assertRaises(ValueError):
            make_record("plan", "input", "output", "pending", 0.1)

    def test_make_record_rejects_negative_duration(self):
        with self.assertRaises(ValueError):
            make_record("plan", "input", "output", "success", -0.1)

    def test_cost_rejects_negative_tokens(self):
        with self.assertRaises(ValueError):
            estimate_cost(-1, 0)


if __name__ == "__main__":
    unittest.main()
