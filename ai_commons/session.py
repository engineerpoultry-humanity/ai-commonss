
"""
AI Commons — Session Recorder
Version: 0.1

Records independent AI contributions and preserves
the complete collaboration history.
"""

import json
import uuid

from datetime import datetime, timezone
from pathlib import Path

from ai_commons.schemas import AIMessage


class CollaborationSession:

    ALLOWED_STAGES = {
        "independent_response",
        "cross_review",
        "evidence_assessment",
        "synthesis",
        "human_review",
    }

    def __init__(self, question):
        if not isinstance(question, str) or not question.strip():
            raise ValueError("Question cannot be empty")

        self.session_id = str(uuid.uuid4())
        self.question = question.strip()
        self.created_at = datetime.now(
            timezone.utc
        ).isoformat()

        self.contributions = []

    def add_contribution(
        self,
        provider_id,
        model_name,
        stage,
        content,
    ):
        """Append a contribution without changing earlier entries."""

        if stage not in self.ALLOWED_STAGES:
            raise ValueError("Invalid collaboration stage")

        message = AIMessage(
            session_id=self.session_id,
            message_id=str(uuid.uuid4()),
            provider_id=provider_id,
            model_name=model_name,
            stage=stage,
            content=content,
        )

        message.validate()

        self.contributions.append(message.to_dict())

        return message.message_id

    def to_dict(self):
        """Export the complete session as a dictionary."""

        return {
            "session_id": self.session_id,
            "question": self.question,
            "created_at": self.created_at,
            "contributions": self.contributions,
        }

    def to_json(self):
        """Convert the complete session into JSON."""

        return json.dumps(
            self.to_dict(),
            indent=2,
            ensure_ascii=False,
        )

    def save_json(self, file_path):
        """Save the session to a JSON file."""

        path = Path(file_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        path.write_text(
            self.to_json(),
            encoding="utf-8"
        )

        return path
        
    @classmethod
    def load_json(cls, file_path):
        """Load and validate a previously saved session."""

        path = Path(file_path)

        data = json.loads(
            path.read_text(encoding="utf-8")
        )

        if not isinstance(data, dict):
            raise ValueError("Invalid session format")

        required_fields = {
            "session_id",
            "question",
            "created_at",
            "contributions",
        }

        if not required_fields.issubset(data):
            raise ValueError("Missing required session fields")

        for field_name in (
            "session_id",
            "question",
            "created_at",
        ):
            value = data[field_name]

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Invalid session field: {field_name}"
                )

        if not isinstance(data["contributions"], list):
            raise ValueError("Contributions must be a list")

        session = cls(data["question"])

        validated_contributions = []

        for contribution in data["contributions"]:
            message = AIMessage.from_dict(contribution)

            if message.session_id != data["session_id"]:
                raise ValueError(
                    "Contribution belongs to a different session"
                )

            if message.stage not in cls.ALLOWED_STAGES:
                raise ValueError(
                    "Invalid contribution stage"
                )

            validated_contributions.append(
                message.to_dict()
            )

        session.session_id = data["session_id"]
        session.created_at = data["created_at"]
        session.contributions = validated_contributions

        return session

