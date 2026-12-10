import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = ROOT / "data" / "raw" / "nigeria_health_baseline.csv"

with INPUT_FILE.open("r", encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

print(f"Total records: {len(rows)}")

for label, field in [
    ("Records by condition", "condition"),
    ("Records by measure", "measure"),
    ("Records by source", "source_id"),
]:
    print(f"\n{label}:")
    for name, count in sorted(Counter(row[field] for row in rows).items()):
        print(f"- {name}: {count}")

estimated = sum(row["estimate_status"] == "estimated" for row in rows)
print(f"\nEstimated records: {estimated}")