"""Validate practice-data.csv against the documented controller logic."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "practice-data.csv"
OUT = ROOT / "results" / "validation-results.csv"
FIELDS = ["reset", "enable", "input_a", "input_b"]

results = []
with SOURCE.open(newline="") as f:
    for row in csv.DictReader(f):
        case_id = row.get("case_id", "")
        try:
            values = {}
            for field in FIELDS:
                raw = row.get(field, "")
                if raw is None or raw.strip() == "":
                    raise ValueError(f"missing value: {field}")
                values[field] = int(raw)
                if values[field] not in (0, 1):
                    raise ValueError(f"{field} must be 0 or 1")
            observed = 0 if values["reset"] else (
                values["enable"] & values["input_a"] & values["input_b"]
            )
            expected_raw = row.get("expected_output", "")
            if expected_raw is None or expected_raw.strip() == "":
                raise ValueError("missing value: expected_output")
            expected = int(expected_raw)
            status = "PASS" if observed == expected else "FAIL"
            note = "Valid binary inputs"
        except (ValueError, TypeError) as exc:
            observed, expected, status, note = "", row.get("expected_output", ""), "REJECTED", str(exc)
        results.append({
            "case_id": case_id, "expected_result": expected,
            "observed_result": observed, "status": status, "notes": note
        })

OUT.parent.mkdir(exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["case_id","expected_result","observed_result","status","notes"])
    writer.writeheader()
    writer.writerows(results)

for item in results:
    print(item)
print(f"\\nSaved validation report: {OUT}")
