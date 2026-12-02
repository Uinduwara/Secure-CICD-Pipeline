import unittest

from killerph.url_analyzer import extract_urls, analyze_url


class TestURLAnalyzer(unittest.TestCase):

    def test_url_extraction(self):
        body = "Visit https://example.com for details."

        self.assertEqual(
            extract_urls(body),
            ["https://example.com"]
        )

    def test_duplicate_urls(self):
        body = "https://example.com https://example.com"

        self.assertEqual(
            len(extract_urls(body)), 1
        )

    def test_http_url(self):
        findings = analyze_url("http://example.com")

        self.assertIn(
            "Unencrypted HTTP connection", findings
        )

    def test_ip_based_url(self):
        findings = analyze_url("https://192.0.2.10/login")

        self.assertIn(
            "IP-based URL detected", findings
        )

    def test_punycode_url(self):
        findings = analyze_url("https://xn--bcher-kva.example")

        self.assertIn(
            "Punycode domain detected", findings
        )

    def test_shortened_url(self):
        findings = analyze_url("https://bit.ly/example")

        self.assertIn(
            "URL shortening service detected", findings
        )

    def test_normal_url(self):
        findings = analyze_url("https://example.com")

        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()