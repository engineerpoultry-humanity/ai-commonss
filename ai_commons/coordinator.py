
"""
AI Commons — Collaboration Coordinator
Version: 0.1

Coordinates manual collaboration between independent AI systems.
"""

from ai_commons.manual_workflow import (
    build_independent_prompt,
    build_cross_review_prompt,
)

from ai_commons.session import CollaborationSession


class CollaborationCoordinator:

    def __init__(self, question, providers=None):
        self.session = CollaborationSession(question)

        self.providers = providers or ["Grok", "Gemini"]

        if len(self.providers) != 2:
            raise ValueError(
                "Prototype currently supports exactly two providers"
            )

        if len(set(self.providers)) != 2:
            raise ValueError(
                "Providers must be different"
            )

        self.state = "created"

    def get_independent_prompt(self):
        if self.state != "created":
            raise ValueError(
                "Independent prompt is only available at session start"
            )

        return build_independent_prompt(
            self.session.question
        )

    def record_independent_response(
        self, provider, response, model_name="unknown"
    ):
        if self.state not in {"created", "collecting"}:
            raise ValueError(
                "Independent response stage is closed"
            )

        if provider not in self.providers:
            raise ValueError("Unknown provider")

        existing = [
            item for item in self.session.contributions
            if item["provider_id"] == provider
            and item["stage"] == "independent_response"
        ]

        if existing:
            raise ValueError(
                "Independent response already recorded for this provider"
            )

        self.session.add_contribution(
            provider,
            model_name,
            "independent_response",
            response,
        )

        self.state = "collecting"

        recorded = [
            item for item in self.session.contributions
            if item["stage"] == "independent_response"
        ]

        if len(recorded) == 2:
            self.state = "independent_complete"

    def get_cross_review_prompt(self, reviewer):
        if self.state not in {
            "independent_complete", "reviewing"
        }:
            raise ValueError(
                "Both independent responses are required first"
            )

        if reviewer not in self.providers:
            raise ValueError("Unknown reviewer")

        peer_provider = next(
            provider for provider in self.providers
            if provider != reviewer
        )

        peer_responses = [
            item for item in self.session.contributions
            if item["provider_id"] == peer_provider
            and item["stage"] == "independent_response"
        ]

        if not peer_responses:
            raise ValueError("Peer response not found")

        self.state = "reviewing"

        return build_cross_review_prompt(
            self.session.question,
            reviewer,
            peer_provider,
            peer_responses[0]["content"],
        )

    def record_cross_review(
        self, reviewer, review, model_name="unknown"
    ):
        if self.state != "reviewing":
            raise ValueError(
                "Cross-review stage has not started"
            )

        if reviewer not in self.providers:
            raise ValueError("Unknown reviewer")

        existing = [
            item for item in self.session.contributions
            if item["provider_id"] == reviewer
            and item["stage"] == "cross_review"
        ]

        if existing:
            raise ValueError(
                "Cross-review already recorded for this reviewer"
            )

        self.session.add_contribution(
            reviewer,
            model_name,
            "cross_review",
            review,
        )

        reviews = [
            item for item in self.session.contributions
            if item["stage"] == "cross_review"
        ]

        if len(reviews) == 2:
            self.state = "review_complete"

    def save(self, file_path):
        return self.session.save_json(file_path)
