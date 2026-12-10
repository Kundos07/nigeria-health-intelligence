import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "data" / "raw" / "nigeria_health_baseline.csv"

REQUIRED_COLUMNS = [
    "record_id", "country", "condition", "measure", "value", "unit",
    "sex", "age_group", "year", "age_standardised", "estimate_status",
    "source_id", "claim", "limitations",
]
ALLOWED_MEASURES = {
    "incidence", "mortality", "prevalence",
    "awareness", "testing", "premature mortality",
}

def main():
    errors = []
    with INPUT_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        missing_columns = set(REQUIRED_COLUMNS) - set(reader.fieldnames or [])
        if missing_columns:
            print("Missing columns:", ", ".join(sorted(missing_columns)))
            raise SystemExit(1)

        rows = list(reader)
        seen_ids = set()

        for number, row in enumerate(rows, start=2):
            for column in REQUIRED_COLUMNS:
                if not (row.get(column) or "").strip():
                    errors.append(f"Row {number}: missing {column}")

            record_id = row["record_id"].strip()
            if record_id in seen_ids:
                errors.append(f"Row {number}: duplicate record_id {record_id}")
            seen_ids.add(record_id)

            try:
                float(row["value"])
            except ValueError:
                errors.append(f"Row {number}: value must be numeric")

            if row["measure"].strip() not in ALLOWED_MEASURES:
                errors.append(f"Row {number}: unsupported measure")

            if row["age_standardised"].strip().lower() not in {"true", "false"}:
                errors.append(f"Row {number}: age_standardised must be true or false")

            try:
                int(row["year"])
            except ValueError:
                errors.append(f"Row {number}: year must be a whole number")

    print(f"Rows checked: {len(rows)}")
    if errors:
        print("Validation failed:")
        for error in errors:
            print("-", error)
        raise SystemExit(1)

    print("Validation passed.")

if __name__ == "__main__":
    main()