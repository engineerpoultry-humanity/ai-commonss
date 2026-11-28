
import unittest

from ai_commons.session import CollaborationSession
from ai_commons.synthesis import CollaborationSynthesis


class TestCollaborationSynthesis(unittest.TestCase):

    def setUp(self):
        self.session = CollaborationSession(
            "How can humanity cooperate?"
        )

        self.session.add_contribution(
            "Grok",
            "test-model",
            "independent_response",
            "Cooperation requires trust."
        )

        self.session.add_contribution(
            "Gemini",
            "test-model",
            "independent_response",
            "Cooperation requires transparency."
        )

        self.synthesis = CollaborationSynthesis(
            self.session
        )

    def test_initial_human_decision_pending(self):
        self.assertEqual(
            self.synthesis.human_decision,
            "pending"
        )

    def test_add_agreement(self):
        self.synthesis.add_agreement(
            "Both support international cooperation.",
            "not_independently_verified"
        )

        self.assertEqual(
            len(self.synthesis.agreements),
            1
        )

    def test_add_disagreement(self):
        self.synthesis.add_disagreement(
            "Different approaches to governance.",
            {
                "Grok": "Decentralised approach",
                "Gemini": "Institutional approach",
            }
        )

        self.assertEqual(
            len(self.synthesis.disagreements),
            1
        )

    def test_evidence_gap(self):
        self.synthesis.add_evidence_gap(
            "Independent evidence is missing."
        )

        self.assertEqual(
            len(self.synthesis.evidence_gaps),
            1
        )

    def test_recommendation_requires_human_review(self):
        self.synthesis.add_recommendation(
            "Create international research partnerships."
        )

        report = self.synthesis.to_dict()

        self.assertEqual(
            report["recommendations"][0]["status"],
            "pending_human_review"
        )

    def test_human_acceptance(self):
        self.synthesis.add_recommendation(
            "Create international research partnerships."
        )

        self.synthesis.record_human_decision(
            "accepted",
            "Reviewed and accepted."
        )

        self.assertEqual(
            self.synthesis.recommendations[0]["status"],
            "human_accepted"
        )

    def test_human_rejection(self):
        self.synthesis.add_recommendation(
            "Test recommendation"
        )

        self.synthesis.record_human_decision(
            "rejected",
            "Insufficient evidence."
        )

        self.assertEqual(
            self.synthesis.recommendations[0]["status"],
            "human_rejected"
        )

    def test_invalid_decision_rejected(self):
        with self.assertRaises(ValueError):
            self.synthesis.record_human_decision(
                "automatic_ai_approval"
            )

    def test_original_contributions_preserved(self):
        report = self.synthesis.to_dict()

        self.assertEqual(
            len(report["original_contributions"]),
            2
        )

        self.assertEqual(
            report["original_contributions"][0]["content"],
            "Cooperation requires trust."
        )


if __name__ == "__main__":
    unittest.main()
