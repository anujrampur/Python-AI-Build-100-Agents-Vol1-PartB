import tempfile
import unittest
from pathlib import Path
from researcher import parse_sources, build_report, read_sources, save_report

SAMPLE = """Title: Official Docs
URL: https://example.com
Notes: Documentation states feature X.
Second note line.

---

Title: Independent Review
URL: https://example.org
Notes: Review mentions limitation Y.
"""

class ResearcherTests(unittest.TestCase):
    def test_parses_two_source_blocks(self):
        sources = parse_sources(SAMPLE)
        self.assertEqual(len(sources), 2)
        self.assertEqual(sources[0]["title"], "Official Docs")

    def test_multiline_notes_preserved(self):
        sources = parse_sources(SAMPLE)
        self.assertIn("Second note line.", sources[0]["notes"])

    def test_empty_input_returns_no_sources(self):
        self.assertEqual(parse_sources(""), [])

    def test_report_includes_question_and_source_titles(self):
        sources = parse_sources(SAMPLE)
        report = build_report("What is feature X?", sources)
        self.assertIn("What is feature X?", report)
        self.assertIn("Official Docs", report)
        self.assertIn("Independent Review", report)

    def test_empty_question_rejected(self):
        with self.assertRaises(ValueError):
            build_report("", parse_sources(SAMPLE))

    def test_no_sources_report_explains_missing_evidence(self):
        report = build_report("Research a topic", [])
        self.assertIn("No source notes were supplied.", report)

    def test_missing_source_file_raises_clear_error(self):
        with tempfile.TemporaryDirectory() as td:
            missing = Path(td) / "missing_sources.txt"
            with self.assertRaises(FileNotFoundError) as ctx:
                read_sources(missing)
            self.assertIn("Source notes file not found", str(ctx.exception))

    def test_report_saving(self):
        report = build_report("Test question", parse_sources(SAMPLE))
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "nested" / "report.md"
            save_report(report, path)
            self.assertTrue(path.exists())
            self.assertIn("Deep Research Report", path.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
