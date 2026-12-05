import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
import main


class MainCliTests(unittest.TestCase):
    def test_cli_uses_real_newlines_in_status_messages(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            main.OUT = Path(temp_dir) / "research_report.md"
            output = io.StringIO()
            with patch("builtins.input", return_value="test topic"), \
                 patch.object(main, "run_research", return_value=("Report body", [])), \
                 redirect_stdout(output):
                main.main()
            captured = output.getvalue()
            self.assertIn("\nSearching and preparing", captured)
            self.assertNotIn("\\nSearching and preparing", captured)
            self.assertIn("\nSources retrieved:", captured)
            self.assertNotIn("\\nSources retrieved:", captured)


if __name__ == "__main__":
    unittest.main()
