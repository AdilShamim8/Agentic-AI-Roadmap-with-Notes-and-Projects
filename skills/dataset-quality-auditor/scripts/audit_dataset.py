#!/usr/bin/env python3
"""Audit one CSV file for quality issues. Read-only; JSON report on stdout.

Standard library only. Structured errors (missing file, bad encoding)
are reported as {"error": ...} with exit code 2, never a traceback.
"""

from __future__ import annotations

import csv
import json
import sys

WARNING_PCT = 1.0  # empties or duplicates above this share of rows: warning


def classify(cell: str) -> str:
    """Numeric or text, for drift detection."""
    try:
        float(cell)
        return "numeric"
    except ValueError:
        return "text"


def audit(path: str) -> dict[str, object]:
    try:
        with open(path, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        return {"error": f"file not found: {path}"}
    except UnicodeDecodeError:
        return {"error": "not valid UTF-8; re-save the file as UTF-8 and retry"}
    except csv.Error as exc:
        return {"error": f"csv parse error: {exc}"}

    checks: list[dict[str, str]] = []
    severity = "info"

    if not rows or (len(rows) == 1 and not any(rows[0])):
        checks.append({"check": "header", "result": "fail",
                        "detail": "empty file"})
        return {"file": path, "rows": 0, "columns": 0,
                "checks": checks, "severity": "blocker"}

    header, data = rows[0], rows[1:]
    n_cols = len(header)
    checks.append({"check": "header", "result": "pass",
                   "detail": f"{n_cols} columns"})

    if not data:
        checks.append({"check": "rows", "result": "info",
                       "detail": "no data rows"})
        return {"file": path, "rows": 0, "columns": n_cols,
                "checks": checks, "severity": "info"}

    # Schema conformance: every row has the header's column count.
    bad = [i for i, r in enumerate(data, start=2) if len(r) != n_cols]
    schema: dict[str, str] = {"check": "schema_conformance", "result": "pass"}
    if bad:
        schema["result"] = "fail"
        schema["detail"] = (f"{len(bad)} rows with wrong column count "
                            f"(first at line {bad[0]})")
        severity = "blocker"
    checks.append(schema)

    # Empty fields, per row.
    rows_with_empty = sum(1 for r in data if any(c.strip() == "" for c in r))
    empty_pct = 100.0 * rows_with_empty / len(data)
    empty_check: dict[str, str] = {"check": "empty_fields", "result": "pass",
                                   "detail": f"{rows_with_empty} rows have empty fields ({empty_pct:.1f} percent)"}
    if empty_pct > WARNING_PCT:
        empty_check["result"] = "warning"
        if severity != "blocker":
            severity = "warning"
    checks.append(empty_check)

    # Duplicate rows.
    seen: set[tuple[str, ...]] = set()
    dupes = 0
    for r in data:
        key = tuple(r)
        if key in seen:
            dupes += 1
        seen.add(key)
    dup_pct = 100.0 * dupes / len(data)
    dup_check: dict[str, str] = {"check": "duplicate_rows", "result": "pass",
                                 "detail": f"{dupes} duplicate rows ({dup_pct:.1f} percent)"}
    if dup_pct > WARNING_PCT:
        dup_check["result"] = "warning"
        if severity != "blocker":
            severity = "warning"
    checks.append(dup_check)

    # Type drift: mixed numeric/text within a column (excluding empties).
    drifted = []
    for col in range(n_cols):
        kinds = {classify(r[col]) for r in data
                 if col < len(r) and r[col].strip() != ""}
        if len(kinds) > 1:
            drifted.append(header[col] if header[col] else f"col{col}")
    drift_check: dict[str, str] = {"check": "type_drift", "result": "pass",
                                   "detail": f"{len(drifted)} columns with mixed types"}
    if drifted:
        drift_check["result"] = "warning"
        drift_check["detail"] = f"mixed types in: {', '.join(drifted)}"
        if severity == "info":
            severity = "warning"
    checks.append(drift_check)

    return {"file": path, "rows": len(data), "columns": n_cols,
            "checks": checks, "severity": severity}


def main() -> int:
    if len(sys.argv) != 2:
        print(json.dumps({"error": "usage: audit_dataset.py <file.csv>"}))
        return 2
    report = audit(sys.argv[1])
    print(json.dumps(report, indent=2))
    return 2 if "error" in report else 0


if __name__ == "__main__":
    raise SystemExit(main())
