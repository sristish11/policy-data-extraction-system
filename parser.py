import re

def parse_policy_data(text):
    data = {}

    # Policy Number
    policy_match = re.search(r'PolicyRef No\.\s*(\d+)', text)
    if policy_match:
        data["policy_number"] = policy_match.group(1)

    # Insured Name
    insured_match = re.search(r'Insured\s+([A-Z\s]+?)\s+Policy Issued', text)
    if insured_match:
        data["insured_name"] = insured_match.group(1).strip()

    # Period of Insurance
    period_match = re.search(
        r'Period of Insurance From .*? (\d{2}/\d{2}/\d{4}) To Midnight of (\d{2}/\d{2}/\d{4})',
        text
    )
    if period_match:
        data["start_date"] = period_match.group(1)
        data["end_date"] = period_match.group(2)

    # Total Premium
    premium_match = re.search(r'TOTAL POLICY PREMIUM\s*`\s*([\d,]+\.\d{2})', text)
    if premium_match:
        data["total_premium"] = premium_match.group(1)

    return data