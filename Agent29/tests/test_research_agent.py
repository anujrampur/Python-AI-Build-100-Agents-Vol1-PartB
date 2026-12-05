import unittest
from unittest.mock import patch
from research_agent import Source, build_source_context, synthesize_report

class ResearchAgentTests(unittest.TestCase):
    def setUp(self):
        self.sources = [
            Source("Example title", "https://example.com/a", "A sample source snippet."),
            Source("Second source", "https://example.org/b", "Another snippet."),
        ]

    def test_source_context_contains_metadata(self):
        context = build_source_context(self.sources)
        self.assertIn("[Source 1]", context)
        self.assertIn("https://example.com/a", context)
        self.assertIn("Another snippet.", context)

    def test_empty_sources_returns_no_results_message(self):
        report = synthesize_report("test topic", [], api_key="dummy", model="test-model")
        self.assertIn("No search results", report)

    def test_missing_api_key_is_reported(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "Missing OPENAI_API_KEY"):
                synthesize_report("question", self.sources, model="test-model")

    def test_placeholder_model_is_rejected(self):
        with patch.dict("os.environ", {"OPENAI_API_KEY":"fake-key"}, clear=True):
            with self.assertRaisesRegex(RuntimeError, "Set OPENAI_MODEL"):
                synthesize_report("question", self.sources, model="replace_with_model")

    def test_search_rejects_blank_query(self):
        from research_agent import search_web
        with self.assertRaisesRegex(ValueError, "query must not be empty"):
            search_web("   ", api_key="dummy")

    def test_search_rejects_nonpositive_max_results(self):
        from research_agent import search_web
        with self.assertRaisesRegex(ValueError, "positive integer"):
            search_web("topic", api_key="dummy", max_results=0)

    def test_search_web_parses_tavily_results(self):
        from research_agent import search_web
        mock_response = type("Response", (), {
            "raise_for_status": lambda self: None,
            "json": lambda self: {"results": [{"title": "T", "url": "https://example.com", "content": "Snippet"}]}
        })()
        with patch("research_agent.requests.post", return_value=mock_response) as post:
            result = search_web("topic", api_key="dummy", max_results=3)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "T")
        self.assertEqual(result[0].snippet, "Snippet")
        self.assertEqual(post.call_args.kwargs["timeout"], 30)

    def test_synthesis_calls_openai_with_source_context(self):
        import sys
        from types import SimpleNamespace
        fake_client = SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: SimpleNamespace(output_text="A grounded report.")))
        fake_openai = SimpleNamespace(OpenAI=lambda **kwargs: fake_client)
        with patch.dict(sys.modules, {"openai": fake_openai}):
            report = synthesize_report("topic", self.sources, api_key="dummy", model="test-model")
        self.assertEqual(report, "A grounded report.")

if __name__ == "__main__":
    unittest.main()
