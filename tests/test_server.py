import unittest
import server
class ValidationTests(unittest.TestCase):
    def test_discord(self):
        self.assertEqual(server.validate_config("Discord", "https://discord.com/api/webhooks/123/abc", "")["target"], "")
    def test_reject_foreign_webhook(self):
        with self.assertRaises(ValueError):
            server.validate_config("Discord", "https://example.org/api/webhooks/123/abc", "")
    def test_telegram(self):
        self.assertEqual(server.validate_config("Telegram", "123:abc", "@test")["target"], "@test")
    def test_linkedin(self):
        with self.assertRaises(ValueError):
            server.validate_config("LinkedIn", "token", "wrong")
    def test_timezone_required(self):
        with self.assertRaises(ValueError):
            server.timestamp("2026-12-11T12:00:00")
    def test_timestamp(self):
        self.assertEqual(server.timestamp("1970-01-01T00:00:00Z"),0)
if __name__ == "__main__":
    unittest.main()
