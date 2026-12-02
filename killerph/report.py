GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

def show_recommendations(level):
    recommendations = {
        "LOW": [
            "Verify the sender before sharing sensitive data.",
            "Remain cautious with links and attachments."
        ],
        "MODERATE": [
            "Verify the sender through a trusted channel.",
            "Avoid opening links until verified."
        ],
        "HIGH": [
            "Do not click links or open attachments.",
            "Do not provide sensitive information.",
            "Report the email to your security team."
        ],
        "CRITICAL": [
            "Do not interact with this email.",
            "Do not click links or download attachments.",
            "Do not provide credentials or personal data.",
            "Report the email to your SOC or IT security team.",
            "Preserve the original email for investigation."
        ]
    }

    print(CYAN + "\n[SECURITY RECOMMENDATIONS]" + RESET)

    for recommendation in recommendations.get(level, []):
        print(YELLOW + "[>] " + recommendation + RESET)


def safe_text(value):
    return "".join(
        char if char.isprintable() else "?"
        for char in str(value)
    )


def show_report(analysis: dict, risk: dict):
    score = risk["risk_score"]
    level = risk["risk_level"]

    colors = {
        "LOW": GREEN,
        "MODERATE": YELLOW,
        "HIGH": RED,
        "CRITICAL": RED
    }

    color = colors.get(level, RESET)

    print(CYAN + "\n" + "=" * 60)
    print("          KPH - EMAIL SECURITY REPORT")
    print("=" * 60 + RESET)

    print("Sender :", safe_text(analysis["sender"]))
    print("Subject:", safe_text(analysis["subject"]))
    print("URLs   :", len(analysis["urls"]))

    print("\n" + "-" * 60)
    print(color + f"Risk Score : {score}/100" + RESET)
    print(color + f"Risk Level : {level}" + RESET)
    print("-" * 60)

    categories = {
        "SENDER ANALYSIS": analysis["sender_findings"],
        "AUTHENTICATION ANALYSIS": analysis["authentication_findings"],
        "KEYWORD ANALYSIS": analysis["keyword_findings"]
    }

    for category, findings in categories.items():
        print(CYAN + f"\n[{category}]" + RESET)

        if findings:
            for finding in findings:
                print(YELLOW + "[!] " + safe_text(finding) + RESET)
        else:
            print(GREEN + "[-] No indicators detected" + RESET)

    print(CYAN + "\n[URL ANALYSIS]" + RESET)

    if analysis["url_findings"]:
        for item in analysis["url_findings"]:
            url = safe_text(item["url"])
            url = url.replace("://", "[://]", 1)

            print("\nURL:", url)

            for finding in item["findings"]:
                print(YELLOW + "[!] " + safe_text(finding) + RESET)
    else:
        print(GREEN + "[-] No URL indicators detected" + RESET)

    show_recommendations(level)

    print("\n" + "=" * 60)
    print("Rule-based risk score, not phishing probability.")
    print("No indicators does not guarantee safety.")
    print("=" * 60)