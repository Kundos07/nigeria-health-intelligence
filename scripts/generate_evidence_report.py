import csv
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "data" / "raw" / "nigeria_health_baseline.csv"
OUTPUT_FILE = ROOT / "research" / "reports" / "day-4-evidence-report.md"


def load_records():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Data file not found: {INPUT_FILE}")

    with INPUT_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def build_report(records):
    condition_counts = Counter(row["condition"] for row in records)
    measure_counts = Counter(row["measure"] for row in records)
    status_counts = Counter(row["estimate_status"] for row in records)

    lines = [
        "# Nigeria Health Intelligence — Evidence Report",
        "",
        f"Generated on: {date.today().isoformat()}",
        "",
        "## Purpose",
        "",
        "This report summarizes the structured baseline dataset. It is not a trend analysis.",
        "",
        "## Dataset summary",
        "",
        f"- Total records: {len(records)}",
        f"- Conditions: {dict(condition_counts)}",
        f"- Measures: {dict(measure_counts)}",
        f"- Estimate statuses: {dict(status_counts)}",
        "",
        "## Evidence records",
        "",
        "| ID | Condition | Measure | Value | Year | Status | Source | Limitation |",
        "|---|---|---|---:|---:|---|---|---|",
    ]

    for row in records:
        lines.append(
            f"| {row['record_id']} | {row['condition']} | {row['measure']} "
            f"| {row['value']} {row['unit']} | {row['year']} "
            f"| {row['estimate_status']} | {row['source_id']} "
            f"| {row['limitations']} |"
        )

    lines.extend([
        "",
        "## Interpretation limits",
        "",
        "- These records are baseline indicators, not a comparable historical series.",
        "- The dataset does not establish that disease incidence is increasing.",
        "- Counts, rates, percentages, and prevalence measure different things.",
        "- Estimates and survey results should be interpreted using their source methods.",
        "",
    ])

    return "\n".join(lines)


def main():
    records = load_records()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(build_report(records), encoding="utf-8")
    print(f"Report generated: {OUTPUT_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as error:
        print(f"Error: {error}")
        raise SystemExit(1)