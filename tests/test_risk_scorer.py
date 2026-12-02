import unittest

from killerph.risk_scorer import calculate_risk


class TestRiskScorer(unittest.TestCase):

    def test_low_risk(self):
        result = calculate_risk({})

        self.assertEqual(result["risk_score"], 0)
        self.assertEqual(result["risk_level"], "LOW")

    def test_moderate_risk(self):
        analysis = {
            "sender_findings": [
                "Sender and Reply-To domain mismatch"
            ]
        }

        result = calculate_risk(analysis)

        self.assertEqual(result["risk_score"], 20)
        self.assertEqual(result["risk_level"], "MODERATE")

    def test_high_risk(self):
        analysis = {
            "authentication_findings": [
                "SPF authentication failure reported",
                "DMARC authentication failure reported"
            ]
        }

        result = calculate_risk(analysis)

        self.assertEqual(result["risk_score"], 40)
        self.assertEqual(result["risk_level"], "HIGH")

    def test_critical_risk(self):
        analysis = {
            "sender_findings": [
                "Sender and Reply-To domain mismatch"
            ],
            "authentication_findings": [
                "SPF authentication failure reported",
                "DKIM authentication failure reported",
                "DMARC authentication failure reported"
            ]
        }

        result = calculate_risk(analysis)

        self.assertEqual(result["risk_score"], 75)
        self.assertEqual(result["risk_level"], "CRITICAL")

    def test_maximum_score(self):
        analysis = {
            "sender_findings": [
                "Sender and Reply-To domain mismatch"
            ],
            "authentication_findings": [
                "SPF authentication failure reported",
                "DKIM authentication failure reported",
                "DMARC authentication failure reported"
            ],
            "url_findings": [
                {
                    "findings": [
                        "IP-based URL detected",
                        "Unencrypted HTTP connection"
                    ]
                }
            ]
        }

        result = calculate_risk(analysis)

        self.assertEqual(result["risk_score"], 100)

    def test_duplicate_findings(self):
        analysis = {
            "sender_findings": [
                "Sender and Reply-To domain mismatch",
                "Sender and Reply-To domain mismatch"
            ]
        }

        result = calculate_risk(analysis)

        self.assertEqual(result["risk_score"], 20)

    def test_keyword_score_limit(self):
        analysis = {
            "keyword_findings": [
                f"Suspicious phrase {i}" for i in range(10)
            ]
        }

        result = calculate_risk(analysis)

        self.assertEqual(result["risk_score"], 20)


if __name__ == "__main__":
    unittest.main()