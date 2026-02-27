from extractor import extract_text_from_pdf
from parser import parse_policy_data
from validator import validate_policy_data
from excel_writer import write_to_excel


def main():
    pdf_path = "samples/sample_policy.pdf"

    text = extract_text_from_pdf(pdf_path)

    parsed_data = parse_policy_data(text)

    is_valid, message = validate_policy_data(parsed_data)

    print("\n--- EXTRACTED DATA ---")
    print(parsed_data)

    print("\n--- VALIDATION RESULT ---")
    print(message)

    if is_valid:
        write_to_excel(parsed_data)
        print("\nData written to Excel successfully.")
    else:
        print("\nData not written due to validation failure.")


if __name__ == "__main__":
    main()