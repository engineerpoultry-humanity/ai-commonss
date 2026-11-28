
"""
AI Commons — Synthesis and Disagreement Engine
Version: 0.1

Structures AI reviews for human evaluation.
Never treats agreement as proof of truth.
"""

from datetime import datetime, timezone


class CollaborationSynthesis:

    def __init__(self, session):
        self.session = session

        self.agreements = []
        self.disagreements = []
        self.evidence_gaps = []
        self.unresolved_questions = []
        self.recommendations = []

        self.human_decision = "pending"
        self.human_notes = ""

    def add_agreement(self, description, evidence_status):
        self.agreements.append({
            "description": description,
            "evidence_status": evidence_status,
        })

    def add_disagreement(self, description, positions):
        self.disagreements.append({
            "description": description,
            "positions": positions,
        })

    def add_evidence_gap(self, description):
        self.evidence_gaps.append(description)

    def add_unresolved_question(self, question):
        self.unresolved_questions.append(question)

    def add_recommendation(self, recommendation):
        self.recommendations.append({
            "recommendation": recommendation,
            "status": "pending_human_review",
        })

    def record_human_decision(self, decision, notes=""):
        allowed = {
            "accepted",
            "rejected",
            "needs_more_research",
        }

        if decision not in allowed:
            raise ValueError("Invalid human decision")

        self.human_decision = decision
        self.human_notes = notes

        if decision == "accepted":
            for item in self.recommendations:
                item["status"] = "human_accepted"

        elif decision == "rejected":
            for item in self.recommendations:
                item["status"] = "human_rejected"

        else:
            for item in self.recommendations:
                item["status"] = "pending_human_review"

    def to_dict(self):
        return {
            "session_id": self.session.session_id,
            "question": self.session.question,
            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "original_contributions": (
                self.session.contributions
            ),
            "agreements": self.agreements,
            "disagreements": self.disagreements,
            "evidence_gaps": self.evidence_gaps,
            "unresolved_questions": self.unresolved_questions,
            "recommendations": self.recommendations,
            "human_review": {
                "decision": self.human_decision,
                "notes": self.human_notes,
            },
        }
