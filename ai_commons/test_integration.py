
import unittest

from ai_commons.coordinator import CollaborationCoordinator
from ai_commons.synthesis import CollaborationSynthesis


class TestCompleteCollaborationSession(unittest.TestCase):

    def test_complete_manual_collaboration(self):

        # 1. Start a collaboration session
        coordinator = CollaborationCoordinator(
            "How can humanity cooperate?"
        )

        self.assertEqual(coordinator.state, "created")

        # 2. Generate the independent prompt
        prompt = coordinator.get_independent_prompt()

        self.assertIn(
            "How can humanity cooperate?",
            prompt
        )

        # 3. Record independent responses
        coordinator.record_independent_response(
            "Grok",
            "Cooperation requires trust."
        )

        coordinator.record_independent_response(
            "Gemini",
            "Cooperation requires transparency."
        )

        self.assertEqual(
            coordinator.state,
            "independent_complete"
        )

        # 4. Generate and record cross-reviews
        for reviewer in coordinator.providers:

            review_prompt = coordinator.get_cross_review_prompt(
                reviewer
            )

            self.assertIn(
                "independent critical-review process",
                review_prompt
            )

            coordinator.record_cross_review(
                reviewer,
                f"{reviewer} completed an independent review."
            )

        self.assertEqual(
            coordinator.state,
            "review_complete"
        )

        # 5. Create the synthesis report
        synthesis = CollaborationSynthesis(
            coordinator.session
        )

        synthesis.add_agreement(
            "Both support international cooperation.",
            "requires_independent_verification"
        )

        synthesis.add_disagreement(
            "Different approaches to governance.",
            {
                "Grok": "Decentralised approach",
                "Gemini": "Institutional approach"
            }
        )

        synthesis.add_evidence_gap(
            "Independent evidence is required."
        )

        synthesis.add_recommendation(
            "Develop international research partnerships."
        )

        # 6. Record human decision
        synthesis.record_human_decision(
            "needs_more_research",
            "Further independent verification is necessary."
        )

        # 7. Verify final report
        report = synthesis.to_dict()

        self.assertEqual(
            report["human_review"]["decision"],
            "needs_more_research"
        )

        self.assertEqual(
            len(report["original_contributions"]),
            4
        )

        self.assertEqual(
            len(report["agreements"]),
            1
        )

        self.assertEqual(
            len(report["disagreements"]),
            1
        )

        self.assertEqual(
            len(report["evidence_gaps"]),
            1
        )

        self.assertEqual(
            report["recommendations"][0]["status"],
            "pending_human_review"
        )


if __name__ == "__main__":
    unittest.main()
