"""Zero-dependency validator for GoHighLevel (GHL) lead webhook payloads."""

import json
import re
import sys

REQUIRED_FIELDS = ("first_name", "email", "phone", "source")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_RE = re.compile(r"^\+?[1-9]\d{7,14}$")


def validate_payload(payload: dict) -> list[str]:
    errors = []
    for field in REQUIRED_FIELDS:
        if not payload.get(field) or not str(payload[field]).strip():
            errors.append(f"Missing required field: {field}")

    email = str(payload.get("email", "")).strip()
    if email and not EMAIL_RE.match(email):
        errors.append(f"Invalid email format: {email}")

    phone = re.sub(r"[\s\-\(\)]", "", str(payload.get("phone", "")))
    if phone and not PHONE_RE.match(phone):
        errors.append(f"Invalid E.164 phone format: {payload.get('phone')}")

    return errors


if __name__ == "__main__":
    sample = {
        "first_name": "Alex",
        "email": "alex@example.com",
        "phone": "+14155550199",
        "source": "meta_ads",
    }
    raw = sys.stdin.read().strip()
    data = json.loads(raw) if raw else sample
    issues = validate_payload(data)
    if issues:
        print("INVALID PAYLOAD:", *issues, sep="\n- ")
        sys.exit(1)
    print("OK: Payload is valid and ready for GHL webhook.")
