
import json
import os
import tempfile
import unittest

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from ai_commons.cli import run_session
from ai_commons.integrity import verify_integrity


class TestCLIIntegrity(unittest.TestCase):

    def test_cli_saves_verified_report(self):

        user_inputs = [
            "How can humanity cooperate?",
            "END",

            "Grok independent response",
            "END",

            "Gemini independent response",
            "END",

            "Grok cross-review",
            "END",

            "Gemini cross-review",
            "END",

            "",  # Agreements
            "",  # Disagreements
            "",  # Evidence gaps
            "",  # Unresolved questions
            "",  # Recommendations

            "3",  # Needs more research
            "Further verification required."
        ]

        with tempfile.TemporaryDirectory() as directory:

            original_directory = os.getcwd()

            try:
                os.chdir(directory)

                output = StringIO()

                with patch(
                    "builtins.input",
                    side_effect=user_inputs
                ):
                    with redirect_stdout(output):
                        run_session()

                session_files = list(
                    Path("sessions").glob("*.json")
                )

                self.assertEqual(
                    len(session_files),
                    1
                )

                report = json.loads(
                    session_files[0].read_text(
                        encoding="utf-8"
                    )
                )

                self.assertTrue(
                    verify_integrity(report)
                )

                self.assertEqual(
                    report["human_review"]["decision"],
                    "needs_more_research"
                )

                self.assertIn(
                    "SHA-256 integrity hash:",
                    output.getvalue()
                )

                self.assertIn(
                    "Integrity verification: True",
                    output.getvalue()
                )

            finally:
                os.chdir(original_directory)


if __name__ == "__main__":
    unittest.main()
