# Interface Spec: Virtual Sensor Monitor (simulated practice case)

All data is synthetic/fictional practice data. No real accounts, systems or personal data are used.

## Input record (one row per sample)

| Field | Type | Allowed values / format | Unit / meaning | Source |
|---|---|---|---|---|
| sample_id | text | Non-empty, e.g. `SAMPLE-0001`. Keep as text. | Identifier | data-dictionary.csv |
| timestamp | text (ISO 8601, UTC) | `YYYY-MM-DDTHH:MM:SSZ` | UTC date/time | data-dictionary.csv |
| sensor | text | `voltage`, `current`, `temperature` | Sensor type (virtual) | data-dictionary.csv |
| value | integer | >= 0 | Unit not stated in source; treated as unitless practice value | data-dictionary.csv |
| threshold | integer | >= 0 | Same unit as `value` (assumed) | data-dictionary.csv |
| status | text | `open`, `pending`, `closed` | Workflow state | data-dictionary.csv |

## Units decision
The data dictionary gives no physical unit for `value` or `threshold`. They are recorded as unitless integers. Sensor names (voltage, current, temperature) are labels only; no conversion is done. A real project would need the units confirmed before use.

## Rules
1. Header must match exactly: `sample_id,timestamp,sensor,value,threshold,status`.
2. A file with zero data rows is rejected. Missing values are never silently filled.
3. Any row that breaks a field rule is flagged with its line number. The rule set above is defined by this spec, not by a client.

## Assumptions
- The 6 fields and 24 records in `practice-data.csv` match the data dictionary.
- Allowed sensor and status sets are taken from values seen in the practice file.
- Values are non-negative; this is an assumption, not a stated requirement.
