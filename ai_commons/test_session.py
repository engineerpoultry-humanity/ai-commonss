
import json
import tempfile
import unittest

from pathlib import Path

from ai_commons.session import CollaborationSession


class TestCollaborationSession(unittest.TestCase):

    def test_session_creation(self):
        session = CollaborationSession(
            "How can humanity cooperate?"
        )

        self.assertTrue(session.session_id)
        self.assertEqual(
            session.question,
            "How can humanity cooperate?"
        )
        self.assertEqual(len(session.contributions), 0)

    def test_add_contribution(self):
        session = CollaborationSession("Test question")

        message_id = session.add_contribution(
            "Grok",
            "test-model",
            "independent_response",
            "Cooperation requires trust."
        )

        self.assertTrue(message_id)
        self.assertEqual(len(session.contributions), 1)
        self.assertEqual(
            session.contributions[0]["provider_id"],
            "Grok"
        )

    def test_preserve_multiple_contributions(self):
        session = CollaborationSession("Test question")

        session.add_contribution(
            "Grok", "model-A",
            "independent_response", "Answer A"
        )

        session.add_contribution(
            "Gemini", "model-B",
            "independent_response", "Answer B"
        )

        self.assertEqual(len(session.contributions), 2)
        self.assertEqual(
            session.contributions[0]["content"],
            "Answer A"
        )
        self.assertEqual(
            session.contributions[1]["content"],
            "Answer B"
        )

    def test_invalid_stage_rejected(self):
        session = CollaborationSession("Test question")

        with self.assertRaises(ValueError):
            session.add_contribution(
                "Grok",
                "test-model",
                "invalid_stage",
                "Test response"
            )

    def test_json_export(self):
        session = CollaborationSession("Test question")

        session.add_contribution(
            "Grok",
            "test-model",
            "independent_response",
            "Test response"
        )

        data = json.loads(session.to_json())

        self.assertEqual(
            data["question"],
            "Test question"
        )
        self.assertEqual(len(data["contributions"]), 1)

    def test_save_json_file(self):
        session = CollaborationSession("Test question")

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "session.json"

            session.save_json(file_path)

            self.assertTrue(file_path.exists())

            data = json.loads(
                file_path.read_text(encoding="utf-8")
            )

            self.assertEqual(
                data["session_id"],
                session.session_id
            )


if __name__ == "__main__":
    unittest.main()
