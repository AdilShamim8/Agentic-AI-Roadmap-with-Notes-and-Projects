# Severity rubric

Loaded when a report must justify or refine a grade. The SKILL.md carries the short definitions; this file carries the reasoning and the borderline calls.

## Blocker

The file cannot be used as-is, independent of what the analysis is.

- No header row. Every downstream assumption breaks; there is no reliable column identity.
- Any row with a column count different from the header. Row-level schema violations are not judgment calls - a missing field means silent data corruption in any consumer that tolerates it.
- Zero bytes or no parsable content.

Why strict: blockers describe the file's fitness, not the analysis's tolerance. A user who says "my tool skips bad rows" is choosing to work around a blocker, not reclassifying it.

## Warning

Usable, but results computed from the file must be caveated.

- Empty fields in more than 1 percent of rows. The threshold is deliberately low: empties are usually silent in analysis (dropped rows, NaN coercion) and the caveat is cheap.
- Duplicate rows above 1 percent. Duplicates bias any aggregate; below the threshold they are usually intentional repeats in some column the script cannot see.
- Mixed types within a column (numeric and text). Downstream parsing either fails or silently drops.

## Info

Everything else, including:

- Header-only files (no data rows) - the file is valid and empty; that is information, not damage.
- Empties or duplicates present but under the warning threshold - report the counts, do not escalate.

## Borderline calls

1. "17 percent of one column is empty." Grade the file, not the column: if total rows-with-empties crosses the threshold it is a warning, and the report names the column. If the column is the analysis's target, say that in prose - the rubric stays file-level.
2. "The duplicates are intentional repeats." The script cannot know intent. Report the count; the user decides. A skill that reclassified based on assumed intent would hide data.
3. "Mixed types but the text rows are headers of sections." That is two datasets in one file - grade it as schema nonconformance reasoning, but the script's column-count check must also be consulted; when in doubt, report both findings and let the user resolve.

## Never

- Never upgrade or downgrade a severity because of the user's tone ("it is urgent" does not make a warning a blocker).
- Never omit a finding because it is small. Info findings still appear in the report.
