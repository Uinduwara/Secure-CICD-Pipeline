from email import policy
from email.parser import BytesParser, Parser


def extract_email_data(message) -> dict:
    if not message.get("From"):
        raise ValueError("Missing From header.")
    body_part = message.get_body(
        preferencelist=("plain", "html")
    )

    body = body_part.get_content() if body_part else ""

    return {
        "from": message.get("From", ""),
        "to": message.get("To", ""),
        "reply_to": message.get("Reply-To", ""),
        "subject": message.get("Subject", ""),
        "date": message.get("Date", ""),
        "return_path": message.get("Return-Path", ""),
        "authentication_results": message.get_all(
            "Authentication-Results", []
        ),
        "body": body
    }


def parse_email(raw_email: str) -> dict:
    message = Parser(
        policy=policy.default
    ).parsestr(raw_email)

    return extract_email_data(message)


def parse_eml(file_path: str) -> dict:
    with open(file_path, "rb") as file:
        message = BytesParser(
            policy=policy.default
        ).parse(file)

    return extract_email_data(message)