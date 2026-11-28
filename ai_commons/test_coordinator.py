
import unittest

from ai_commons.coordinator import CollaborationCoordinator


class TestCollaborationCoordinator(unittest.TestCase):

    def setUp(self):
        self.coordinator = CollaborationCoordinator(
            "How can humanity cooperate?",
            ["Grok", "Gemini"]
        )

    def test_initial_state(self):
        self.assertEqual(
            self.coordinator.state,
            "created"
        )

    def test_same_independent_prompt(self):
        prompt = self.coordinator.get_independent_prompt()

        self.assertIn(
            "How can humanity cooperate?",
            prompt
        )

    def test_record_both_responses(self):
        self.coordinator.record_independent_response(
            "Grok", "Answer from Grok"
        )

        self.coordinator.record_independent_response(
            "Gemini", "Answer from Gemini"
        )

        self.assertEqual(
            self.coordinator.state,
            "independent_complete"
        )

    def test_cannot_review_before_both_answers(self):
        self.coordinator.record_independent_response(
            "Grok", "Answer from Grok"
        )

        with self.assertRaises(ValueError):
            self.coordinator.get_cross_review_prompt(
                "Gemini"
            )

    def test_cross_review_uses_peer_response(self):
        self.coordinator.record_independent_response(
            "Grok", "Grok original answer"
        )

        self.coordinator.record_independent_response(
            "Gemini", "Gemini original answer"
        )

        prompt = self.coordinator.get_cross_review_prompt(
            "Gemini"
        )

        self.assertIn(
            "Grok original answer",
            prompt
        )

    def test_duplicate_original_response_rejected(self):
        self.coordinator.record_independent_response(
            "Grok", "First answer"
        )

        with self.assertRaises(ValueError):
            self.coordinator.record_independent_response(
                "Grok", "Second answer"
            )

    def test_unknown_provider_rejected(self):
        with self.assertRaises(ValueError):
            self.coordinator.record_independent_response(
                "Unknown", "Answer"
            )

    def test_both_reviews_complete(self):
        self.coordinator.record_independent_response(
            "Grok", "Grok answer"
        )

        self.coordinator.record_independent_response(
            "Gemini", "Gemini answer"
        )

        self.coordinator.get_cross_review_prompt("Grok")
        self.coordinator.get_cross_review_prompt("Gemini")

        self.coordinator.record_cross_review(
            "Grok", "Gemini's answer needs more evidence."
        )

        self.coordinator.record_cross_review(
            "Gemini", "Grok's answer has useful arguments."
        )

        self.assertEqual(
            self.coordinator.state,
            "review_complete"
        )

    def test_duplicate_review_rejected(self):
        self.coordinator.record_independent_response(
            "Grok", "Grok answer"
        )

        self.coordinator.record_independent_response(
            "Gemini", "Gemini answer"
        )

        self.coordinator.get_cross_review_prompt("Grok")

        self.coordinator.record_cross_review(
            "Grok", "Review of Gemini"
        )

        with self.assertRaises(ValueError):
            self.coordinator.record_cross_review(
                "Grok", "Replacement review"
            )


if __name__ == "__main__":
    unittest.main()
