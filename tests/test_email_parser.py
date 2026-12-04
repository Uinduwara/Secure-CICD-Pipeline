import tempfile
import unittest
from pathlib import Path

from killerph.email_parser import parse_email, parse_eml


class TestEmailParser(unittest.TestCase):

    def test_valid_email(self):
        raw_email = (
            "From: sender@example.com\n"
            "To: receiver@example.com\n"
            "Subject: Test Email\n"
            "\n"
            "Hello, this is a test email."
        )

        result = parse_email(raw_email)

        self.assertEqual(
            result["from"], "sender@example.com"
        )
        self.assertEqual(
            result["subject"], "Test Email"
        )
        self.assertIn("Hello", result["body"])

    def test_missing_sender(self):
        with self.assertRaises(ValueError):
            parse_email("Hello, this is not an email.")

    def test_empty_email(self):
        with self.assertRaises(ValueError):
            parse_email("")

    def test_eml_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.eml"

            path.write_text(
                "From: sender@example.com\n"
                "Subject: EML Test\n"
                "\n"
                "Test email body.",
                encoding="utf-8"
            )

            result = parse_eml(str(path))

            self.assertEqual(
                result["subject"], "EML Test"
            )
            self.assertIn(
                "Test email body.", result["body"]
            )


if __name__ == "__main__":
    unittest.main()