RISK_WEIGHTS = {
    "Unencrypted HTTP connection": 10,
    "IP-based URL detected": 20,
    "Punycode domain detected": 15,
    "URL shortening service detected": 10,
    "Malformed URL": 10,
    "Sender and Reply-To domain mismatch": 20,
    "SPF authentication failure reported": 15,
    "DKIM authentication failure reported": 15,
    "DMARC authentication failure reported": 25,
    "SPF authentication softfail reported": 5
}


def calculate_risk(analysis: dict) -> dict:
    findings = set()

    for item in analysis.get("url_findings", []):
        findings.update(item["findings"])

    findings.update(analysis.get("sender_findings", []))
    findings.update(analysis.get("authentication_findings", []))

    score = sum(
        RISK_WEIGHTS.get(finding, 0)
        for finding in findings
    )

    keyword_count = len(
        set(analysis.get("keyword_findings", []))
    )

    score += min(keyword_count * 5, 20)

    score = min(score, 100)

    if score >= 70:
        level = "CRITICAL"
    elif score >= 40:
        level = "HIGH"
    elif score >= 20:
        level = "MODERATE"
    else:
        level = "LOW"

    return {
        "risk_score": score,
        "risk_level": level
    }