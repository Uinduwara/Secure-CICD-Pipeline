import unittest
import tempfile
from pathlib import Path

from killerph.email_parser import parse_email, parse_eml
from killerph.detector import analyze_email
from killerph.risk_scorer import calculate_risk


class TestIntegration(unittest.TestCase):

    def test_phishing_email(self):
        raw_email = (
            "From: security@example.com\n"
            "Reply-To: verify@example.net\n"
            "Subject: Urgent action required\n"
            "Authentication-Results: mx.example.org; "
            "spf=fail; dkim=fail; dmarc=fail\n"
            "\n"
            "Please verify your account.\n"
            "http://192.0.2.10/login"
        )

        email_data = parse_email(raw_email)
        analysis = analyze_email(email_data)
        risk = calculate_risk(analysis)

        self.assertEqual(risk["risk_score"], 100)
        self.assertEqual(risk["risk_level"], "CRITICAL")

    def test_normal_email(self):
        raw_email = (
            "From: colleague@example.com\n"
            "Subject: Team Meeting\n"
            "Authentication-Results: mx.example.com; "
            "spf=pass; dkim=pass; dmarc=pass\n"
            "\n"
            "Our meeting is on Monday."
        )

        email_data = parse_email(raw_email)
        analysis = analyze_email(email_data)
        risk = calculate_risk(analysis)

        self.assertEqual(risk["risk_score"], 0)
        self.assertEqual(risk["risk_level"], "LOW")

    def test_eml_integration(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.eml"

            path.write_text(
                "From: sender@example.com\n"
                "Reply-To: reply@example.net\n"
                "Subject: Account Notice\n"
                "\n"
                "Please verify your account.",
                encoding="utf-8"
            )

            email_data = parse_eml(str(path))
            analysis = analyze_email(email_data)
            risk = calculate_risk(analysis)

            self.assertEqual(risk["risk_score"], 25)
            self.assertEqual(
                risk["risk_level"], "MODERATE"
            )


if __name__ == "__main__":
    unittest.main()