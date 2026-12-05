import unittest
from reviewer import review_source

class CodeReviewerTests(unittest.TestCase):
    def test_detect_empty_collection_division(self):
        findings = review_source("def avg(x):\n    return sum(x) / len(x)\n")
        self.assertTrue(any(f.category == "edge_case" for f in findings))

    def test_detect_sql_concatenation(self):
        src = 'query = "SELECT * FROM users WHERE name = " + name'
        findings = review_source(src)
        self.assertTrue(any(f.category == "security" for f in findings))

    def test_detect_hardcoded_password(self):
        findings = review_source("password = 'admin123'")
        self.assertTrue(any(f.category == "secret" for f in findings))

    def test_syntax_error(self):
        findings = review_source("def broken(:")
        self.assertEqual(findings[0].category, "syntax")
        self.assertEqual(findings[0].severity, "ERROR")

    def test_clean_code_has_no_findings(self):
        findings = review_source("def add(a, b):\n    return a + b\n")
        self.assertEqual(findings, [])

if __name__ == "__main__":
    unittest.main()
