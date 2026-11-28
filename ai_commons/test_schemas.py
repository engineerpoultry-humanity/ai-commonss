
import unittest
import json

from ai_commons.schemas import AIMessage


class TestAIMessage(unittest.TestCase):

    def create_message(self):
            return AIMessage(
                        session_id="session-001",
                                    message_id="message-001",
                                                provider_id="provider-A",
                                                            model_name="test-model",
                                                                        stage="independent_response",
                                                                                    content="Cooperation should be based on evidence."
                                                                                            )

                                                                                                def test_valid_message(self):
                                                                                                        message = self.create_message()
                                                                                                                self.assertTrue(message.validate())

                                                                                                                    def test_json_conversion(self):
                                                                                                                            message = self.create_message()

                                                                                                                                    json_data = message.to_json()
                                                                                                                                            restored = AIMessage.from_json(json_data)

                                                                                                                                                    self.assertEqual(
                                                                                                                                                                message.session_id,
                                                                                                                                                                            restored.session_id
                                                                                                                                                                                    )
                                                                                                                                                                                            self.assertEqual(
                                                                                                                                                                                                        message.content,
                                                                                                                                                                                                                    restored.content
                                                                                                                                                                                                                            )

                                                                                                                                                                                                                                def test_dictionary_conversion(self):
                                                                                                                                                                                                                                        message = self.create_message()

                                                                                                                                                                                                                                                data = message.to_dict()

                                                                                                                                                                                                                                                        self.assertEqual(
                                                                                                                                                                                                                                                                    data["provider_id"],
                                                                                                                                                                                                                                                                                "provider-A"
                                                                                                                                                                                                                                                                                        )

                                                                                                                                                                                                                                                                                            def test_missing_required_field(self):
                                                                                                                                                                                                                                                                                                    message = self.create_message()
                                                                                                                                                                                                                                                                                                            message.content = ""

                                                                                                                                                                                                                                                                                                                    with self.assertRaises(ValueError):
                                                                                                                                                                                                                                                                                                                                message.validate()

                                                                                                                                                                                                                                                                                                                                    def test_invalid_status(self):
                                                                                                                                                                                                                                                                                                                                            message = self.create_message()
                                                                                                                                                                                                                                                                                                                                                    message.status = "unknown"

                                                                                                                                                                                                                                                                                                                                                            with self.assertRaises(ValueError):
                                                                                                                                                                                                                                                                                                                                                                        message.validate()

                                                                                                                                                                                                                                                                                                                                                                            def test_negative_latency(self):
                                                                                                                                                                                                                                                                                                                                                                                    message = self.create_message()
                                                                                                                                                                                                                                                                                                                                                                                            message.latency_ms = -10

                                                                                                                                                                                                                                                                                                                                                                                                    with self.assertRaises(ValueError):
                                                                                                                                                                                                                                                                                                                                                                                                                message.validate()


                                                                                                                                                                                                                                                                                                                                                                                                                if __name__ == "__main__":
                                                                                                                                                                                                                                                                                                                                                                                                                    unittest.main()
                                                                                                                                                                                                                                                                                                                                                                                                                    