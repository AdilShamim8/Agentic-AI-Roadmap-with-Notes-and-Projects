#!/usr/bin/env python3
"""Validate a Markdown report's structure. Read-only; JSON on stdout.

Standard library only. Structured errors (missing file) are reported as
{"error": ...} with exit code 2, never a traceback.
"""

from __future__ import annotations

import json
import re
import sys

REQUIRED = ["summary", "findings", "recommendations"]
PLACEHOLDERS = ["[...]", "TODO", "XXX", "<<", "【"]
MAX_RECOMMENDATIONS = 5
HEADING = re.compile(r"^#{1,6}\s+(.*)$", re.MULTILINE)
NUMBERED = re.compile(r"^\s*\d+[.)]\s+", re.MULTILINE)


def validate(path: str) -> dict[str, object]:
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        return {"error": f"file not found: {path}"}
    except UnicodeDecodeError:
        return {"error": "not valid UTF-8; re-save the file as UTF-8 and retry"}

    checks: list[dict[str, str]] = []
    severity = "info"

    if not text.strip():
        checks.append({"check": "file", "result": "fail", "detail": "empty file"})
        return {"file": path, "checks": checks, "severity": "blocker"}

    headings = [m.group(1).strip().lower() for m in HEADING.finditer(text)]

    # Required sections, case-insensitive, any heading level.
    missing = [s for s in REQUIRED if s not in headings]
    sec: dict[str, str] = {"check": "required_sections", "result": "pass"}
    if missing:
        sec["result"] = "fail"
        sec["detail"] = f"missing sections: {', '.join(missing)}"
        severity = "blocker"
    checks.append(sec)

    # Surviving placeholders.
    lines = text.splitlines()
    found = [(i + 1, ph) for i, line in enumerate(lines)
             for ph in PLACEHOLDERS if ph in line]
    ph: dict[str, str] = {"check": "placeholders", "result": "pass"}
    if found:
        ph["result"] = "fail"
        shown = ", ".join(f"line {n} '{pat}'" for n, pat in found[:3])
        more = "" if len(found) <= 3 else f" and {len(found) - 3} more"
        ph["detail"] = f"{len(found)} placeholders remain: {shown}{more}"
        severity = "blocker"
    checks.append(ph)

    # Numbered findings inside the Findings section.
    findings = NUMBERED.findall(_section(text, "findings") or "")
    num: dict[str, str] = {"check": "numbered_findings", "result": "pass",
                           "detail": f"{len(findings)} numbered findings"}
    if _section(text, "findings") and not findings:
        num["result"] = "warning"
        num["detail"] = "findings section exists but has no numbered items"
        if severity == "info":
            severity = "warning"
    checks.append(num)

    # Recommendations list length.
    recs = NUMBERED.findall(_section(text, "recommendations") or "")
    rec: dict[str, str] = {"check": "recommendations", "result": "pass",
                           "detail": f"{len(recs)} recommendations"}
    if len(recs) > MAX_RECOMMENDATIONS:
        rec["result"] = "warning"
        rec["detail"] = (f"{len(recs)} recommendations "
                         f"(max {MAX_RECOMMENDATIONS})")
        if severity == "info":
            severity = "warning"
    checks.append(rec)

    return {"file": path, "checks": checks, "severity": severity}


def _section(text: str, name: str) -> str | None:
    """Return the body of the first heading whose title matches name."""
    pattern = re.compile(
        rf"^#{{1,6}}\s+{re.escape(name)}\s*$", re.IGNORECASE | re.MULTILINE
    )
    match = pattern.search(text)
    if match is None:
        return None
    rest = text[match.end():]
    nxt = re.search(r"^#{1,6}\s+", rest, re.MULTILINE)
    return rest[: nxt.start()] if nxt else rest


def main() -> int:
    if len(sys.argv) != 2:
        print(json.dumps({"error": "usage: validate_report.py <file.md>"}))
        return 2
    report = validate(sys.argv[1])
    print(json.dumps(report, indent=2))
    return 2 if "error" in report else 0


if __name__ == "__main__":
    raise SystemExit(main())
