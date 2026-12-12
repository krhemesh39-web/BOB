import unittest
from brain import understand, reply
from security import requires_confirmation
from ai_client import ask_ai


class BobBrainTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(understand("வணக்கம்")["intent"], "greeting")

    def test_time(self):
        self.assertEqual(understand("what time is it")["intent"], "time")

    def test_exit(self):
        self.assertEqual(reply("exit"), "__EXIT__")

    def test_name(self):
        self.assertIn("BOB", reply("your name"))

    def test_call_is_flagged(self):
        self.assertTrue(requires_confirmation("call Shankar"))

    def test_device_action_is_flagged(self):
        self.assertTrue(requires_confirmation("turn on the light"))

    def test_normal_question_not_flagged(self):
        self.assertFalse(requires_confirmation("tell me a story"))

    def test_ai_is_offline_without_credentials(self):
        import os
        old_key = os.environ.pop("BOB_API_KEY", None)
        old_model = os.environ.pop("BOB_MODEL", None)
        try:
            self.assertIsNone(ask_ai("hello"))
        finally:
            if old_key is not None:
                os.environ["BOB_API_KEY"] = old_key
            if old_model is not None:
                os.environ["BOB_MODEL"] = old_model


if __name__ == "__main__":
    unittest.main()
