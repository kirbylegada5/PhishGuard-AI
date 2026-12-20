
import re


def analyze_threat(email_text):
    """
    Identify suspicious indicators in an email.
    This is rule-based analysis, separate from ML prediction.
    """

    text = email_text.lower()

    indicators = {
        "Urgency or Threatening Language": [
            "urgent",
            "immediately",
            "action required",
            "account suspended",
            "account will be closed",
            "within 24 hours",
            "verify now",
            "final warning",
            "failure to respond",
            "permanent suspension"
        ],

        "Credential Requests": [
            "password",
            "login credentials",
            "verify your account",
            "confirm your identity",
            "enter your credentials",
            "reset your password",
            "username and password",
            "sign in to your account",
            "login information"
        ],

        "Financial Requests": [
            "bank account",
            "banking information",
            "banking details",
            "bank account details",
            "credit card",
            "payment required",
            "wire transfer",
            "send money",
            "billing information",
            "financial information",
            "payroll information",
            "payroll details",
            "update your banking information",
            "confirm your banking information",
            "update bank details",
            "direct deposit information",
            "salary payment details"
        ],

        "Sensitive Information Requests": [
            "personal information",
            "government id",
            "social security number",
            "tax identification number",
            "date of birth",
            "update your personal details",
            "submit your personal information",
            "confirm your details"
        ],

        "Unexpected Rewards": [
            "you have won",
            "congratulations",
            "claim your prize",
            "free gift",
            "lottery winner",
            "cash prize"
        ]
    }

    findings = []

    # Check suspicious language
    for category, keywords in indicators.items():
        matched = [
            keyword for keyword in keywords
            if keyword in text
        ]

        if matched:
            findings.append({
                "category": category,
                "matches": matched
            })

    # Extract URLs
    urls = re.findall(
        r'https?://[^\s<>"\']+|www\.[^\s<>"\']+',
        email_text,
        flags=re.IGNORECASE
    )

    # Remove common trailing punctuation
    urls = [
        url.rstrip(".,;:!?)\"]}")
        for url in urls
    ]

    if urls:
        findings.append({
            "category": "URLs Detected",
            "matches": urls
        })

    # Detect IP-address-based URLs
    ip_pattern = r'https?://(?:\d{1,3}\.){3}\d{1,3}(?::\d+)?'

    ip_urls = re.findall(
        ip_pattern,
        email_text,
        flags=re.IGNORECASE
    )

    if ip_urls:
        findings.append({
            "category": "IP-Based URLs",
            "matches": ip_urls
        })

    return findings


if __name__ == "__main__":

    sample_email = """
    Our payroll department has updated its employee information system.

    Please confirm your banking information to ensure your salary
    is processed correctly.

    http://example.com/employee-payroll
    """

    results = analyze_threat(sample_email)

    print("PHISHGUARD AI - THREAT ANALYSIS")
    print("----------------------------------")

    if results:
        for result in results:
            print("\nCategory:", result["category"])
            print("Matches:", ", ".join(result["matches"]))
    else:
        print("No suspicious indicators detected.")
