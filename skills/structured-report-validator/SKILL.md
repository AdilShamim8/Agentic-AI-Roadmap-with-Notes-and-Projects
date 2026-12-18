---
name: structured-report-validator
description: Validates a Markdown report against a fixed structure using a deterministic script - required sections, numbered findings, no leftover placeholders. Use when the user asks to validate, check, or QA a report before delivery. Validation only - does not write or fix reports.
license: MIT
compatibility: Requires Python 3.10+ to run the validation script.
metadata:
  author: agentic-ai-roadmap
  version: "1.0.0"
---

# Structured report validator

Run the deterministic validator over a Markdown report and return its findings. The file is never modified.

## Steps

1. Confirm the file path exists and is readable. If not, say `Error: file not found at <path>` and stop.
2. Run the validation script and read its JSON report:
   `python scripts/validate_report.py <file.md>`
3. Report findings in the script's order, quoting counts from the report. Do not re-derive the checks by reading the report yourself - the script is the source of truth.
4. A report is deliverable only when the JSON says `"severity": "info"`. Anything at `warning` or `blocker` must be fixed by the author first.
5. If asked to fix the report, say this skill validates only and stop.

## What the script checks

- Blocker: a required section heading is missing (Summary, Findings, Recommendations - case-insensitive at heading level), or a placeholder pattern survives (`[...]`, `TODO`, `XXX`, `<<`, `【`).
- Warning: findings exist but are not numbered, or the Recommendations section holds more than five items.
- Info: everything passes; counts reported.

## Example

Input: `python scripts/validate_report.py report.md`
Output (abridged):

```json
{
  "file": "report.md",
  "checks": [
    {"check": "required_sections", "result": "pass"},
    {"check": "placeholders", "result": "fail",
     "detail": "2 placeholders remain: line 14 '[...]', line 30 'TODO'"},
    {"check": "numbered_findings", "result": "pass"}
  ],
  "severity": "blocker"
}
```

Report: "Blocker - two placeholders survive at lines 14 and 30; the report is not deliverable until they are filled."

## Edge cases

- Non-Markdown input: the script reports it; recommend saving as `.md` or providing the raw text path.
- Empty file: blocker, "empty file".
- Sections present but mis-ordered: currently a warning, not a blocker - report it and note the expected order (Summary, Findings, Recommendations).

## Scope

Read-only validation of one file. No fixes, no rewrites, no network, no writes. The script touches its argument and stdout only.
