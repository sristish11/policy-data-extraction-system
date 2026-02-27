import os
from openpyxl import Workbook, load_workbook


def write_to_excel(data, file_path="output/premium_register.xlsx"):

    # Create output folder if not exists
    os.makedirs("output", exist_ok=True)

    # Check if file exists
    if not os.path.exists(file_path):
        # Create new workbook
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Premium Register"

        # Add header row
        headers = [
            "Policy Number",
            "Insured Name",
            "Start Date",
            "End Date",
            "Total Premium"
        ]
        sheet.append(headers)

        workbook.save(file_path)

    # Load existing workbook
    workbook = load_workbook(file_path)
    sheet = workbook.active

    # Append data row
    row = [
        data.get("policy_number"),
        data.get("insured_name"),
        data.get("start_date"),
        data.get("end_date"),
        data.get("total_premium"),
    ]

    sheet.append(row)

    workbook.save(file_path)