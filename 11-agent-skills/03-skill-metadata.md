# Skill metadata

Module: 11-agent-skills
Chapter: 03-skill-metadata
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Write spec-valid SKILL.md frontmatter for every field
- Use the description as the routing surface it actually is
- Validate metadata the way a runtime does - and know the failure messages

## Prerequisites

- [02 Skill directory structure](02-skill-directory-structure.md)

## Why this matters

At startup, an agent loads only the `name` and `description` of every skill. That makes the description the entire routing surface: it is not documentation, it is the index your runtime searches and the model reads to decide relevance. Most "my skill never activates" complaints are description bugs, not runtime bugs.

## The fields, per the specification

| Field | Required | Constraints |
|---|---|---|
| `name` | yes | Max 64 characters; lowercase letters, digits, hyphens; no leading/trailing or consecutive hyphens; must match the parent directory name |
| `description` | yes | Max 1,024 characters; non-empty; says what the skill does and when to use it |
| `license` | no | License name, or a reference to a bundled license file |
| `compatibility` | no | Max 500 characters; environment requirements (product, packages, network) |
| `metadata` | no | String-to-string map; free extension point (`author`, `version`, ...) |
| `allowed-tools` | no | Space-separated pre-approved tools (experimental) |

Two rules deserve their own line. First, `name` must equal the directory name - the runtime's identity check. Second, `metadata` values are strings; a `version: 1.0` YAML float is invalid, `version: "1.0"` is correct - a classic validation failure.

## Writing the description

The spec's own good example is the pattern: what it does, plus when to use it, plus the trigger vocabulary. For a skill from this repository:

```yaml
---
name: dataset-quality-auditor
description: Audits CSV datasets for empty fields, duplicate rows, type drift,
  and schema violations using a deterministic script, then grades severity.
  Use when the user asks to check, clean, or validate a dataset or CSV file
  before analysis.
---
```

Three properties to check before shipping any description:

1. Triggers: the words a user would actually say ("check", "validate", "dataset", "CSV") appear in it.
2. Exclusions: where a neighbor skill exists, say what NOT to route here ("does not fix the data - see dataset cleaner").
3. Honesty: only capabilities the skill's body can actually deliver. A description promising "repairs broken CSVs" on an auditor routes traffic the skill then fumbles - an activation that over-promises is worse than no skill.

## Validation

The specification ships a reference validator (`skills-ref validate ./my-skill`). The runtime in this repository implements the same checks in Python ([examples/skill_runtime_demo.py](../../examples/skill_runtime_demo.py)): name pattern, name-equals-directory, description presence and length, and metadata types. Run it in CI; a skill that fails validation should fail the build, because an invalid skill is invisible to strict runtimes and ambiguously visible to lenient ones - the worst of both.

## Common mistakes

- The generic description ("helps with data"). No triggers, no routing, silent dead weight in the index.
- `name` with uppercase or underscores - `Dataset_Auditor` fails validation everywhere.
- Version numbers as YAML numbers instead of quoted strings.
- Copying the skill's internal procedure into the description. The description routes; the body teaches. 1,024 characters is a ceiling, not a target.

## Independent exercise

Write frontmatter for a hypothetical `meeting-notes-formatter` skill: valid name, a description with three trigger phrases and one exclusion, a `metadata` block with a quoted version, and a compatibility note. Validate it mentally against the table, then against the runtime if you have it running.

## Retrieval questions

1. Which two fields load at startup, and what does that make the description?
2. Name three validation rules for `name` and the identity rule specifically.
3. What must a `metadata` value's type be, and what is the classic mistake?
4. Why is an over-promising description worse than a missing skill?

## Mastery checkpoint

You can write a routing-quality description for any skill in one pass, and read someone else's frontmatter and list its validation failures in under a minute.

## References

- [Agent Skills specification - SKILL.md format](https://agentskills.io/specification.md)
- The five [example skills](../../skills/) - each frontmatter written to this standard

## Previous and next

Previous: [02 Directory structure](02-skill-directory-structure.md). Next: [04 Writing skill instructions](04-writing-skill-instructions.md).
