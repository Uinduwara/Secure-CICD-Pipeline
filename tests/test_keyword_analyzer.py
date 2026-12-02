import unittest

from killerph.keyword_analyzer import analyze_keywords


class TestKeywordAnalyzer(unittest.TestCase):

    def test_suspicious_subject(self):
        email_data = {
            "subject": "Urgent action required",
            "body": ""
        }

        self.assertIn(
            "Suspicious phrase detected: urgent action required",
            analyze_keywords(email_data)
        )

    def test_suspicious_body(self):
        email_data = {
            "subject": "Account Notice",
            "body": "Please verify your account."
        }

        self.assertIn(
            "Suspicious phrase detected: verify your account",
            analyze_keywords(email_data)
        )

    def test_case_insensitive(self):
        email_data = {
            "body": "VERIFY YOUR ACCOUNT"
        }

        self.assertIn(
            "Suspicious phrase detected: verify your account",
            analyze_keywords(email_data)
        )

    def test_duplicate_keywords(self):
        email_data = {
            "body": "Click here. Click here."
        }

        self.assertEqual(
            len(analyze_keywords(email_data)), 1
        )

    def test_normal_email(self):
        email_data = {
            "subject": "Team Meeting",
            "body": "Our meeting is on Monday."
        }

        self.assertEqual(
            analyze_keywords(email_data), []
        )

    def test_empty_content(self):
        self.assertEqual(analyze_keywords({}), [])


if __name__ == "__main__":
    unittest.main()