import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "data" / "raw" / "nigeria_health_baseline.csv"

REQUIRED_COLUMNS = {
    "record_id", "country", "condition", "measure", "value", "unit",
    "sex", "age_group", "year", "age_standardised", "estimate_status",
    "source_id", "claim", "limitations",
}

ALLOWED_MEASURES = {
    "incidence", "mortality", "prevalence",
    "awareness", "testing", "premature mortality",
}
ALLOWED_STATUSES = {"estimated", "survey-based", "observed", "modelled"}

EXPECTED_UNITS = {
    "incidence": {"cases", "per 100000"},
    "mortality": {"deaths", "per 100000"},
    "prevalence": {"percent", "5-year prevalent cases"},
    "awareness": {"percent"},
    "testing": {"percent"},
    "premature mortality": {"percent"},
}


def main():
    if not INPUT_FILE.exists():
        print(f"Error: data file not found at {INPUT_FILE}")
        raise SystemExit(1)

    with INPUT_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        columns = set(reader.fieldnames or [])
        missing_columns = REQUIRED_COLUMNS - columns

        if missing_columns:
            print("Validation failed: missing columns:")
            for column in sorted(missing_columns):
                print(f"- {column}")
            raise SystemExit(1)

        rows = list(reader)

    errors = []
    seen_ids = set()

    for row_number, row in enumerate(rows, start=2):
        for column in REQUIRED_COLUMNS:
            if not (row.get(column) or "").strip():
                errors.append(f"Row {row_number}: missing {column}")

        record_id = row["record_id"].strip()
        if record_id in seen_ids:
            errors.append(f"Row {row_number}: duplicate record_id '{record_id}'")
        seen_ids.add(record_id)

        measure = row["measure"].strip()
        unit = row["unit"].strip()
        status = row["estimate_status"].strip()
        age_standardised = row["age_standardised"].strip().lower()

        try:
            value = float(row["value"])
            if value < 0:
                errors.append(f"Row {row_number}: value cannot be negative")
        except (ValueError, TypeError):
            errors.append(f"Row {row_number}: value must be numeric")

        try:
            year = int(row["year"])
            if year < 1900 or year > date.today().year:
                errors.append(f"Row {row_number}: year is outside the allowed range")
        except (ValueError, TypeError):
            errors.append(f"Row {row_number}: year must be a whole number")

        if measure not in ALLOWED_MEASURES:
            errors.append(f"Row {row_number}: unsupported measure '{measure}'")
        elif unit not in EXPECTED_UNITS[measure]:
            errors.append(
                f"Row {row_number}: unexpected unit '{unit}' for measure '{measure}'"
            )

        if status not in ALLOWED_STATUSES:
            errors.append(f"Row {row_number}: unsupported estimate_status '{status}'")

        if age_standardised not in {"true", "false"}:
            errors.append(f"Row {row_number}: age_standardised must be true or false")

        if age_standardised == "true" and unit != "per 100000":
            errors.append(
                f"Row {row_number}: age-standardised records must use "
                "'per 100000' units"
            )

    print(f"Rows checked: {len(rows)}")
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print("Validation passed.")


if __name__ == "__main__":
    main()