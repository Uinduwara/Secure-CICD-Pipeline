import unittest

from killerph.header_analyzer import (
    analyze_authentication,
    analyze_sender,
    extract_domain,
)


class TestHeaderAnalyzer(unittest.TestCase):

    def test_extract_domain(self):
        result = extract_domain(
            "Security Team <security@example.com>"
        )
        self.assertEqual(result, "example.com")

    def test_sender_mismatch(self):
        email_data = {
            "from": "sender@example.com",
            "reply_to": "reply@example.net"
        }

        self.assertIn(
            "Sender and Reply-To domain mismatch",
            analyze_sender(email_data)
        )

    def test_matching_sender(self):
        email_data = {
            "from": "sender@example.com",
            "reply_to": "reply@example.com"
        }

        self.assertEqual(analyze_sender(email_data), [])

    def test_authentication_failure(self):
        email_data = {
            "authentication_results": [
                "spf=fail; dkim=fail; dmarc=fail"
            ]
        }

        findings = analyze_authentication(email_data)

        self.assertIn(
            "SPF authentication failure reported", findings
        )
        self.assertIn(
            "DKIM authentication failure reported", findings
        )
        self.assertIn(
            "DMARC authentication failure reported", findings
        )

    def test_authentication_pass(self):
        email_data = {
            "authentication_results": [
                "spf=pass; dkim=pass; dmarc=pass"
            ]
        }

        self.assertEqual(
            analyze_authentication(email_data), []
        )

    def test_missing_authentication(self):
        email_data = {"authentication_results": []}

        self.assertIn(
            "Authentication-Results header missing",
            analyze_authentication(email_data)
        )

    def test_spf_softfail(self):
        email_data = {
            "authentication_results": ["spf=softfail"]
        }

        self.assertIn(
            "SPF authentication softfail reported",
            analyze_authentication(email_data)
        )


if __name__ == "__main__":
    unittest.main()