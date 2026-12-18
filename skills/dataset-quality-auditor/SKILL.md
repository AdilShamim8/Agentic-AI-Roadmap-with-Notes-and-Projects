---
name: dataset-quality-auditor
description: Audits CSV datasets for empty fields, duplicate rows, type drift, and schema violations using a deterministic script, then grades severity. Use when the user asks to check, clean, or validate a dataset or CSV file before analysis. Audits only - does not fix or modify data.
license: MIT
compatibility: Requires Python 3.10+ to run the audit script.
metadata:
  author: agentic-ai-roadmap
  version: "1.0.0"
---

# Dataset quality auditor

Run a deterministic audit over a CSV file and report findings with severity grades. The file is never modified.

## Steps

1. Confirm the file path exists and is readable. If not, say `Error: file not found at <path>` and stop.
2. Run the audit script and read its JSON report:
   `python scripts/audit_dataset.py <file.csv>`
3. Grade severity using the definitions below. Do not recompute the checks yourself - the script is the source of truth.
4. Report findings as a list ordered by severity (blockers first). Quote the counts from the report; do not round or embellish.
5. If asked to fix anything, say this skill audits only and stop. Fixing is a different skill.

## Severity definitions

- Blocker: the file cannot be used as-is - no header row, or any row with a different column count than the header.
- Warning: usable but degraded - empty fields or duplicate rows above 1 percent of rows, or any column with mixed types.
- Info: cosmetic or informational - counts below thresholds, zero-row files.

## Example

Input: `python scripts/audit_dataset.py orders.csv`
Output (abridged):

```json
{
  "file": "orders.csv",
  "rows": 500,
  "columns": 6,
  "checks": [
    {"check": "header", "result": "pass"},
    {"check": "schema_conformance", "result": "fail", "detail": "12 rows with 5 columns instead of 6"}
  ],
  "severity": "blocker"
}
```

Report: "Blocker - 12 rows do not match the 6-column header; fix or drop those rows before analysis."

## Edge cases

- Empty file (zero bytes): report as blocker, detail "empty file".
- Header only, no data rows: report as info, detail "no data rows".
- Delimiter detection: the script assumes comma-delimited with a header; if the JSON reports a parse error, ask the user for the real format instead of guessing.
- Encoding errors: the script reports them; recommend a re-save as UTF-8.

## Scope

Read-only audit of one CSV file. No fixes, no merges, no network, no writes. The script touches its argument and stdout only.
