
"""
AI Commons — Common Message Schema
Version: 0.2

Defines a shared, traceable message format for independent AI systems.
"""

from dataclasses import dataclass, asdict, field
from datetime import datetime, timezone
from typing import Optional
import json


SCHEMA_VERSION = "0.2"


@dataclass
class AIMessage:
    """Standard message exchanged between AI systems."""

        session_id: str
            message_id: str
                provider_id: str
                    model_name: str
                        stage: str
                            content: str

                                timestamp: str = field(
                                        default_factory=lambda: datetime.now(
                                                    timezone.utc
                                                            ).isoformat()
                                                                )

                                                                    schema_version: str = SCHEMA_VERSION
                                                                        prompt_version: Optional[str] = None
                                                                            prompt_hash: Optional[str] = None
                                                                                token_usage: Optional[dict] = None
                                                                                    latency_ms: Optional[int] = None
                                                                                        status: str = "success"
                                                                                            error: Optional[dict] = None

                                                                                                def validate(self):
                                                                                                        """Check that the message contains valid information."""

                                                                                                                required_fields = {
                                                                                                                            "session_id": self.session_id,
                                                                                                                                        "message_id": self.message_id,
                                                                                                                                                    "provider_id": self.provider_id,
                                                                                                                                                                "model_name": self.model_name,
                                                                                                                                                                            "stage": self.stage,
                                                                                                                                                                                        "content": self.content,
                                                                                                                                                                                                }

                                                                                                                                                                                                        for name, value in required_fields.items():
                                                                                                                                                                                                                    if not isinstance(value, str) or not value.strip():
                                                                                                                                                                                                                                    raise ValueError(
                                                                                                                                                                                                                                                        f"Missing or invalid field: {name}"
                                                                                                                                                                                                                                                                        )

                                                                                                                                                                                                                                                                                if self.status not in {
                                                                                                                                                                                                                                                                                            "success", "failed", "timeout"
                                                                                                                                                                                                                                                                                                    }:
                                                                                                                                                                                                                                                                                                                raise ValueError("Invalid message status")

                                                                                                                                                                                                                                                                                                                        if self.latency_ms is not None and self.latency_ms < 0:
                                                                                                                                                                                                                                                                                                                                    raise ValueError("Latency cannot be negative")

                                                                                                                                                                                                                                                                                                                                            return True

                                                                                                                                                                                                                                                                                                                                                def to_dict(self):
                                                                                                                                                                                                                                                                                                                                                        """Convert the message into a dictionary."""

                                                                                                                                                                                                                                                                                                                                                                self.validate()
                                                                                                                                                                                                                                                                                                                                                                        return asdict(self)

                                                                                                                                                                                                                                                                                                                                                                            def to_json(self):
                                                                                                                                                                                                                                                                                                                                                                                    """Convert the message into JSON."""

                                                                                                                                                                                                                                                                                                                                                                                            return json.dumps(
                                                                                                                                                                                                                                                                                                                                                                                                        self.to_dict(),
                                                                                                                                                                                                                                                                                                                                                                                                                    indent=2,
                                                                                                                                                                                                                                                                                                                                                                                                                                ensure_ascii=False
                                                                                                                                                                                                                                                                                                                                                                                                                                        )

                                                                                                                                                                                                                                                                                                                                                                                                                                            @classmethod
                                                                                                                                                                                                                                                                                                                                                                                                                                                def from_dict(cls, data):
                                                                                                                                                                                                                                                                                                                                                                                                                                                        """Create a message from a dictionary."""

                                                                                                                                                                                                                                                                                                                                                                                                                                                                message = cls(**data)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                        message.validate()
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                return message

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    @classmethod
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        def from_json(cls, json_data):
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                """Create a message from JSON."""

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        data = json.loads(json_data)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                return cls.from_dict(data)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                