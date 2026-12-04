import ipaddress
import re
from urllib.parse import urlparse


def extract_urls(body: str) -> list[str]:
    pattern = r'https?://[^\s<>"\']+'

    urls = re.findall(pattern, body, flags=re.IGNORECASE)

    urls = [url.rstrip(".,;!?)]}") for url in urls]

    return list(dict.fromkeys(urls))


def analyze_url(url: str) -> list[str]:
    findings = []

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname or ""
    except ValueError:
        return ["Malformed URL"]

    if parsed.scheme.lower() == "http":
        findings.append("Unencrypted HTTP connection")

    try:
        ipaddress.ip_address(hostname)
        findings.append("IP-based URL detected")
    except ValueError:
        pass

    if any(part.startswith("xn--")
           for part in hostname.split(".")):
        findings.append("Punycode domain detected")

    shorteners = {
        "bit.ly",
        "tinyurl.com",
        "t.co",
        "is.gd",
        "ow.ly"
    }

    if hostname.rstrip(".") in shorteners:
        findings.append("URL shortening service detected")

    return findings