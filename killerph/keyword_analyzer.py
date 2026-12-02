import re


PHISHING_KEYWORDS = [
    "urgent action required",
    "verify your account",
    "account suspended",
    "account has been suspended",
    "account closure",
    "confirm your password",
    "reset your password",
    "immediate action",
    "immediate payment",
    "claim your reward",
    "you have won",
    "limited time",
    "click here",
    "update your information",
    "unusual activity",
    "security alert"
]


def analyze_keywords(email_data: dict) -> list[str]:
    findings = []

    subject = email_data.get("subject", "")
    body = email_data.get("body", "")

    text = f"{subject} {body}".lower()
    text = " ".join(text.split())

    for keyword in PHISHING_KEYWORDS:
        pattern = r"\b" + re.escape(keyword) + r"\b"

        if re.search(pattern, text):
            findings.append(
                f"Suspicious phrase detected: {keyword}"
            )

    return findings