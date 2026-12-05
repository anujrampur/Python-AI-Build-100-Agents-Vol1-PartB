import unittest
import pandas as pd
from cleaner import inspect_data, clean_data

class DataCleaningTests(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            "student_id": ["1", "2", "2"],
            "name": ["  ALICE  SMITH ", "Bob", "Bob"],
            "age": ["12", "", ""],
            "class": ["6", "7", "7"],
            "city": [" rampur ", "Lakhimpur", "Lakhimpur"],
        })

    def test_duplicate_detection(self):
        self.assertEqual(inspect_data(self.df)["duplicate_rows"], 1)

    def test_text_normalization(self):
        cleaned = clean_data(self.df)
        self.assertEqual(cleaned.loc[0, "name"], "Alice Smith")
        self.assertEqual(cleaned.loc[0, "city"], "Rampur")

    def test_duplicate_removal(self):
        cleaned = clean_data(self.df)
        self.assertEqual(len(cleaned), 2)

    def test_invalid_age_kept_missing(self):
        cleaned = clean_data(self.df)
        self.assertTrue(pd.isna(cleaned.loc[1, "age"]))

    def test_missing_name_not_fabricated(self):
        df = self.df.copy()
        df.loc[0, "name"] = " "
        cleaned = clean_data(df)
        self.assertTrue(pd.isna(cleaned.loc[0, "name"]))

if __name__ == "__main__":
    unittest.main()
