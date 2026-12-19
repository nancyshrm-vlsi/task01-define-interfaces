"""Validate the sensor monitor practice data against the interface spec.

Usage: python3 scripts/validate.py
Reads the original inputs and synthetic cases, writes the working output and
the filled validation record. Uses only the Python standard library.
"""
import csv
import os
import re
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage", "current", "temperature"}
STATUSES = {"open", "pending", "closed"}


def check_row(row):
    errors = []
    if not row.get("sample_id"):
        errors.append("sample_id is empty")
    try:
        datetime.strptime(row.get("timestamp", ""), "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        errors.append("timestamp is not ISO 8601 UTC (YYYY-MM-DDTHH:MM:SSZ)")
    if row.get("sensor") not in SENSORS:
        errors.append(f"sensor '{row.get('sensor')}' not in allowed set")
    for name in ("value", "threshold"):
        raw = row.get(name, "")
        if not re.fullmatch(r"-?\d+", raw or ""):
            errors.append(f"{name} '{raw}' is not an integer")
        elif int(raw) < 0:
            errors.append(f"{name} {raw} is negative (allowed: >= 0)")
    if row.get("status") not in STATUSES:
        errors.append(f"status '{row.get('status')}' not in allowed set")
    return errors


def validate(path, working_out=None):
    """Return (passed, summary) for one CSV file."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            return False, f"header mismatch: {reader.fieldnames}"
        rows = list(reader)
    if not rows:
        return False, "rejected: no data rows"
    problems = []
    out_rows = []
    for i, row in enumerate(rows, start=2):  # line 1 is the header
        errs = check_row(row)
        if errs:
            problems.append(f"line {i}: " + "; ".join(errs))
        out_rows.append({**row, "validation": "OK" if not errs else "FAIL"})
    if working_out:
        with open(working_out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS + ["validation"])
            w.writeheader()
            w.writerows(out_rows)
    if problems:
        return False, f"{len(problems)} row(s) failed: " + " | ".join(problems)
    return True, f"{len(rows)} rows, 0 errors"


def main():
    orig = os.path.join(ROOT, "data/original/practice-data.csv")
    work = os.path.join(ROOT, "data/working/practice-data_validated.csv")
    empty = os.path.join(ROOT, "data/synthetic/empty_input.csv")
    bad = os.path.join(ROOT, "data/synthetic/constraint_violation.csv")

    t1_ok, t1 = validate(orig, working_out=work)
    t2_ok, t2 = validate(empty)
    t3_ok, t3 = validate(bad)

    # A case passes when the observed outcome matches the expected outcome.
    cases = [
        ("T01", "Normal input (practice-data.csv, 24 records)",
         "All 24 rows accepted, 0 errors", t1, t1_ok,
         "data/working/practice-data_validated.csv"),
        ("T02", "Missing or empty input (header only, synthetic)",
         "Rejected with 'no data rows'", t2, not t2_ok and "no data rows" in t2,
         "data/synthetic/empty_input.csv"),
        ("T03", "Constraint violation (synthetic: bad status, bad sensor, negative value)",
         "Rejected; lines 2 and 3 flagged", t3, not t3_ok and "line 2" in t3 and "line 3" in t3,
         "data/synthetic/constraint_violation.csv"),
    ]
    path = os.path.join(ROOT, "validation/validation-results.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
        for tid, name, expected, observed, ok, ev in cases:
            w.writerow([tid, name, expected, observed, "PASS" if ok else "FAIL", ev])
            print(f"{tid} {'PASS' if ok else 'FAIL'} | {observed}")


if __name__ == "__main__":
    main()
