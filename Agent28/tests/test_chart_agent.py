import tempfile
import unittest
from pathlib import Path
import pandas as pd
from chart_agent import profile_data, suggest_charts, create_charts, _ordered_trend_values

class ChartAgentTests(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "group": ["A", "A", "B", "B"],
            "value": [10, 20, 15, 25],
            "other": [1, 2, 3, 4],
        })

    def test_profile_counts_and_types(self):
        profile = profile_data(self.df)
        self.assertEqual(profile["rows"], 4)
        self.assertIn("value", profile["numeric_columns"])
        self.assertIn("group", profile["categorical_columns"])

    def test_suggestions_for_mixed_data(self):
        suggestions = suggest_charts(self.df)
        self.assertTrue(any(item["chart"] == "bar" for item in suggestions))
        self.assertTrue(any(item["chart"] == "histogram" for item in suggestions))
        self.assertTrue(any(item["chart"] == "scatter" for item in suggestions))

    def test_chart_files_created(self):
        with tempfile.TemporaryDirectory() as tmp:
            outputs = create_charts(self.df, Path(tmp))
            self.assertGreaterEqual(len(outputs), 3)
            self.assertTrue(all(Path(path).exists() for path in outputs))

    def test_trend_suggestion_is_reported(self):
        suggestions = suggest_charts(self.df.assign(month=["January", "February", "March", "April"]))
        self.assertTrue(any(item["chart"] == "line" for item in suggestions))

    def test_month_names_are_sorted_chronologically(self):
        series = pd.Series([3, 1, 2], index=["March", "January", "February"])
        ordered = _ordered_trend_values(series)
        self.assertEqual(ordered.index.tolist(), ["January", "February", "March"])
        self.assertEqual(ordered.tolist(), [1, 2, 3])

    def test_numeric_only_data(self):
        numeric_df = pd.DataFrame({"x": [1, 2, 3], "y": [3, 2, 1]})
        suggestions = suggest_charts(numeric_df)
        self.assertFalse(any(item["chart"] == "bar" for item in suggestions))
        self.assertTrue(any(item["chart"] == "scatter" for item in suggestions))

if __name__ == "__main__":
    unittest.main()
