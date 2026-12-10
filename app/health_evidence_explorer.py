import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "raw" / "nigeria_health_baseline.csv"


def load_records():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Data file not found: {DATA_FILE}")

    with DATA_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def search_records(records, search_term):
    term = search_term.lower()
    return [
        record for record in records
        if term in record["condition"].lower()
        or term in record["measure"].lower()
    ]


def format_record(record):
    if record["age_standardised"].lower() == "true":
        rate_type = "Age-standardised"
    else:
        rate_type = "Not age-standardised"

    return (
        f"\nCondition: {record['condition']}\n"
        f"Measure: {record['measure']}\n"
        f"Value: {record['value']} {record['unit']}\n"
        f"Country: {record['country']}\n"
        f"Year: {record['year']}\n"
        f"Population: {record['sex']}, {record['age_group']}\n"
        f"Rate type: {rate_type}\n"
        f"Estimate status: {record['estimate_status']}\n"
        f"Source ID: {record['source_id']}\n"
        f"Claim: {record['claim']}\n"
        f"Limitation: {record['limitations']}\n"
    )


def print_summary(records):
    conditions = sorted({record["condition"] for record in records})
    measures = sorted({record["measure"] for record in records})

    print("\nDataset summary")
    print("---------------")
    print(f"Total records: {len(records)}")
    print(f"Conditions: {', '.join(conditions)}")
    print(f"Measures: {', '.join(measures)}")


def main():
    print("--------------------------------")
    print("Health Evidence Explorer")
    print("This tool is for research and public-health education.")
    print("It does not diagnose disease or provide personal treatment advice.")

    records = load_records()
    print_summary(records)

    while True:
        search_term = input(
            "\nSearch by condition or measure (all/quit): "
        ).strip()

        if search_term.lower() == "quit":
            print("Goodbye.")
            break

        if search_term.lower() == "all":
            matches = records
        else:
            matches = search_records(records, search_term)

        if not matches:
            print("No matching evidence was found.")
        else:
            print(f"\nFound {len(matches)} record(s).")
            for record in matches:
                print(format_record(record))


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as error:
        print(f"\nError: {error}")
    except PermissionError:
        print("\nError: permission denied while reading the data file.")