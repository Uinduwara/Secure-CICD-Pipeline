import re
from email.utils import parseaddr



def extract_domain(address: str) -> str:
    email_address = parseaddr(address)[1]

    if "@" not in email_address:
        return ""

    return email_address.rsplit("@", 1)[1].lower()


def analyze_sender(email_data: dict) -> list[str]:
    findings = []

    sender_domain = extract_domain(
        email_data.get("from", "")
    )

    reply_domain = extract_domain(
        email_data.get("reply_to", "")
    )

    if sender_domain and reply_domain:
        if sender_domain != reply_domain:
            findings.append(
                "Sender and Reply-To domain mismatch"
            )

    return findings

def analyze_authentication(email_data: dict) -> list[str]:
    findings = []

    headers = email_data.get("authentication_results", [])

    if not headers:
        return ["Authentication-Results header missing"]

    for header in headers:
        results = re.findall(
            r"\b(spf|dkim|dmarc)\s*=\s*([a-z]+)\b",
            str(header),
            flags=re.IGNORECASE
        )

        for mechanism, result in results:
            mechanism = mechanism.upper()
            result = result.lower()

            if result == "fail":
                findings.append(
                    f"{mechanism} authentication failure reported"
                )

            elif result == "softfail":
                findings.append(
                    f"{mechanism} authentication softfail reported"
                )

    return list(dict.fromkeys(findings))