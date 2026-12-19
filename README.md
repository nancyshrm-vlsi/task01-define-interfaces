# Task 01: Define interfaces (Sensor monitor, simulated)

Fictional practice case. Inputs are synthetic or supplied practice data.

## Contents
- `interface_spec.md`: the interface spec (fields, types, units, rules).
- `scripts/validate.py`: checks the data against the spec and writes outputs.
- `data/original/`: unchanged copies of the supplied inputs (practice-data.csv, data-dictionary.csv, validation-template.csv).
- `data/working/practice-data_validated.csv`: working output (original rows plus a `validation` column).
- `data/synthetic/`: synthetic test inputs (empty file, constraint violation).
- `validation/validation-results.csv`: filled validation record (3 cases).

## Workflow (original to output)
1. Copy the original input to `data/original/` (kept unchanged).
2. Read `data-dictionary.csv` and write the spec in `interface_spec.md`.
3. Run `python3 scripts/validate.py` from the repo root. It reads `data/original/practice-data.csv`, writes `data/working/practice-data_validated.csv`, and records the three test cases in `validation/validation-results.csv`.
4. Compare the observed result with the expected result for each case.

## Reproduce
```
python3 scripts/validate.py
```
Needs Python 3 only (standard library). Expected output: T01, T02, T03 all PASS.

## Validation summary
| ID | Case | Expected | Result |
|---|---|---|---|
| T01 | Normal input (24 records) | All accepted | PASS (24 rows, 0 errors) |
| T02 | Header-only (empty) input | Rejected, "no data rows" | PASS |
| T03 | Synthetic: bad status, bad sensor, negative value | Rejected, lines 2 and 3 flagged | PASS |

## Limitations
- Units for `value` and `threshold` are unknown; treated as unitless.
- Constraint rules (allowed sets, non-negative values) are assumed from the practice data, not from a real specification.
- Only three test cases; this is a small practice dataset, not a performance or load test.
- `validation-results.csv` stores text results. The template's column types were inferred as float because its cells were empty, so it is not a numeric file.
