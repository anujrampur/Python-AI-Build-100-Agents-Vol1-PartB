import tempfile
import unittest
from pathlib import Path
import pandas as pd
from insights_agent import analyze_sales, write_report, create_business_charts

class BusinessInsightsTests(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "month": ["January", "January", "February", "February"],
            "product": ["Notebook", "Pen", "Notebook", "Pen"],
            "revenue": [100, 50, 200, 100],
            "units": [10, 5, 20, 10],
        })

    def test_totals(self):
        result = analyze_sales(self.df)
        self.assertEqual(result["total_revenue"], 450.0)
        self.assertEqual(result["total_units"], 45)

    def test_best_product_and_month(self):
        result = analyze_sales(self.df)
        self.assertEqual(result["best_product"], "Notebook")
        self.assertEqual(result["best_month"], "February")

    def test_missing_required_columns(self):
        with self.assertRaisesRegex(ValueError, "missing required columns"):
            analyze_sales(self.df.drop(columns=["units"]))

    def test_empty_dataset_rejected(self):
        with self.assertRaisesRegex(ValueError, "no rows"):
            analyze_sales(self.df.iloc[0:0])

    def test_all_chart_types_created(self):
        with tempfile.TemporaryDirectory() as tmp:
            charts = create_business_charts(self.df, Path(tmp))
            self.assertEqual(len(charts), 5)
            self.assertTrue(all(Path(path).exists() for path in charts))

    def test_unrecognized_month_rejected(self):
        bad = self.df.copy()
        bad.loc[0, "month"] = "Smarch"
        with self.assertRaisesRegex(ValueError, "Unrecognized month"):
            analyze_sales(bad)

    def test_missing_numeric_values_rejected(self):
        bad = self.df.copy()
        bad.loc[0, "revenue"] = None
        with self.assertRaisesRegex(ValueError, "missing values"):
            analyze_sales(bad)

    def test_constant_variable_correlation_is_not_nan(self):
        constant = self.df.copy()
        constant["units"] = 5
        result = analyze_sales(constant)
        self.assertIsNone(result["revenue_units_correlation"])
        self.assertTrue(any("could not be calculated" in item for item in result["observations"]))

    def test_charts_accept_numeric_strings(self):
        string_df = self.df.copy()
        string_df["revenue"] = string_df["revenue"].astype(str)
        string_df["units"] = string_df["units"].astype(str)
        with tempfile.TemporaryDirectory() as tmp:
            charts = create_business_charts(string_df, Path(tmp))
            self.assertEqual(len(charts), 5)
            self.assertTrue(all(Path(path).exists() for path in charts))

    def test_chart_validation_rejects_invalid_month(self):
        bad = self.df.copy()
        bad.loc[0, "month"] = "Smarch"
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, "Unrecognized month"):
                create_business_charts(bad, Path(tmp))

    def test_report_generated(self):
        result = analyze_sales(self.df)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.md"
            write_report(result, path)
            self.assertTrue(path.exists())
            self.assertIn("Business Insights Report", path.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
