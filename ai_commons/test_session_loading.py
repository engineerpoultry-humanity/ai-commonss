
import json
import tempfile
import unittest
from pathlib import Path

from ai_commons.session import CollaborationSession


class TestSessionLoading(unittest.TestCase):

    def create_session(self):
        session = CollaborationSession(
            "How can humanity cooperate?"
        )

        session.add_contribution(
            "Grok",
            "test-model",
            "independent_response",
            "Cooperation requires trust."
        )

        return session

    def test_load_saved_session(self):
        session = self.create_session()

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "session.json"

            session.save_json(file_path)
            loaded = CollaborationSession.load_json(file_path)

            self.assertEqual(
                loaded.session_id,
                session.session_id
            )

            self.assertEqual(
                loaded.question,
                session.question
            )

            self.assertEqual(
                loaded.contributions,
                session.contributions
            )

    def test_missing_required_field(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "invalid.json"

            file_path.write_text(
                json.dumps({"question": "Test"}),
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                CollaborationSession.load_json(file_path)

    def test_invalid_contributions_type(self):
        session = self.create_session()
        data = session.to_dict()
        data["contributions"] = "not a list"

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "invalid.json"

            file_path.write_text(
                json.dumps(data),
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                CollaborationSession.load_json(file_path)

    def test_mismatched_contribution_session_id(self):
        session = self.create_session()
        data = session.to_dict()

        data["contributions"][0]["session_id"] = "different-session"

        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "invalid.json"

            file_path.write_text(
                json.dumps(data),
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                CollaborationSession.load_json(file_path)


if __name__ == "__main__":
    unittest.main()
