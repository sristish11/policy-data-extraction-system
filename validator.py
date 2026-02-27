from datetime import datetime

def validate_policy_data(data):
    required_fields = [
        "policy_number",
        "insured_name",
        "start_date",
        "end_date",
        "total_premium"
    ]

    # Check missing fields
    for field in required_fields:
        if field not in data or not data[field]:
            return False, f"Missing field: {field}"

    # Validate premium numeric
    try:
        premium = float(data["total_premium"].replace(",", ""))
        if premium <= 0:
            return False, "Premium must be greater than 0"
    except:
        return False, "Premium is not numeric"

    # Validate date logic
    try:
        start = datetime.strptime(data["start_date"], "%d/%m/%Y")
        end = datetime.strptime(data["end_date"], "%d/%m/%Y")
        if start >= end:
            return False, "Start date must be before end date"
    except:
        return False, "Invalid date format"

    return True, "Validation successful"