from killerph.url_analyzer import extract_urls, analyze_url
from killerph.header_analyzer import analyze_sender
from killerph.header_analyzer import analyze_authentication
from killerph.keyword_analyzer import analyze_keywords


def analyze_email(email_data: dict) -> dict:
    urls = extract_urls(email_data.get("body", ""))

    url_findings = []

    for url in urls:
        findings = analyze_url(url)

        if findings:
            url_findings.append({
                "url": url,
                "findings": findings
            })

    return {
        "subject": email_data.get("subject", ""),
        "sender": email_data.get("from", ""),
        "urls": urls,
        "url_findings": url_findings,
        "sender_findings": analyze_sender(email_data),
        "authentication_findings": analyze_authentication(email_data),
        "keyword_findings": analyze_keywords(email_data)
    }