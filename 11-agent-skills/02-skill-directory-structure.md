# Skill directory structure

Module: 11-agent-skills
Chapter: 02-skill-directory-structure
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Lay out a skill directory to the Agent Skills specification
- Know which files are required, which are conventional, and why the conventions exist
- Keep a SKILL.md body small by moving bulk into the right neighbor file

## Prerequisites

- [01 Skills vs tools, prompts, workflows, agents](01-skills-vs-tools-prompts-workflows.md)

## Why this matters

The directory is the unit of portability. Every skills-compatible runtime in the ecosystem reads the same shape, so structure is not style - it is the contract that makes your expertise loadable anywhere. A skill that follows the spec works in a different agent product tomorrow without changes; a skill that improvises the layout works only in your runtime.

## The layout

```mermaid
flowchart TD
    S["my-skill/"] --> R["SKILL.md (required)"]
    S --> SC["scripts/ (optional)"]
    S --> RF["references/ (optional)"]
    S --> AS["assets/ (optional)"]
    R --> FM["YAML frontmatter: name, description, ..."]
    R --> BD["Markdown body: the instructions"]
    SC --> SC1["executable code, self-contained"]
    RF --> RF1["REFERENCE.md, domain files"]
    AS --> AS1["templates, schemas, data"]
```

The required part is one file: `SKILL.md` with YAML frontmatter and a Markdown body. Everything else is convention:

- `scripts/` holds executable code the agent may run - self-contained, with clear errors, handling its own edge cases. Supported languages depend on the runtime; Python and shell are the common ones.
- `references/` holds documents the agent reads on demand - a deep reference, form definitions, domain rules. Small, focused files beat one long one, because each is loaded whole.
- `assets/` holds static resources - templates, schemas, lookup tables, example images. The agent uses them without necessarily reading them as text.

Any additional files are allowed; the three directories are where runtimes and other agents look first.

## The sizing discipline

The specification's guidance, and the rule this repository's own skills follow: keep the SKILL.md body under about 500 lines (and ideally under 5,000 tokens), because the whole body loads into context on activation. Move the deep material one level down:

- The body carries the procedure and the decision points.
- `references/` carries the exhaustive tables and the history.
- `scripts/` carries anything deterministic - never make an agent re-derive what a script computes.
- `assets/` carries the fill-in templates the agent will hand to or return to the user.

File references stay one level deep from SKILL.md (link to `references/REFERENCE.md`, not to `references/a/b/c.md`) so the agent can resolve them without path logic.

## Worked example

The repository's [dataset quality auditor](../../skills/dataset-quality-auditor/SKILL.md) shows the full shape:

- `SKILL.md` - frontmatter, when to activate, the audit procedure, and the severity definitions (the body the agent loads).
- `scripts/audit_dataset.py` - the deterministic checks: empty fields, duplicate rows, type drift, schema conformance. The agent runs it rather than eyeballing 500 rows.
- `references/severity-rubric.md` - the grading detail, loaded only when the agent must justify a rating.

An agent auditing a CSV loads the body (small), runs the script (exact), and opens the rubric only for the borderline case. That is the structure doing the token economics.

## Common mistakes

- A 1,200-line SKILL.md. It works, then your context budget does not. Split by audience of the information: always-needed in the body, on-demand in references.
- Code pasted into the Markdown body instead of a script. The agent will re-type it, with typos. Scripts are executable; bodies are not.
- Templates embedded in the body as inline text instead of assets - every use re-reads them, and updates fork silently.
- Deep nesting under references/ that the spec's one-level guidance exists to prevent.

## Independent exercise

Take the [structured report validator](../../skills/structured-report-validator/SKILL.md) and restructure it wrongly on purpose: move its script inline into the body, merge its references in, and note the resulting line count. Then restore it and write two sentences on what the restore changed about when each part loads.

## Retrieval questions

1. Which file is required, and what two things must it contain?
2. Where does a deterministic check belong - body, script, or reference - and why?
3. What is the sizing guidance for SKILL.md, and what does exceeding it cost?
4. Why are file references kept one level deep?

## Mastery checkpoint

Given a 900-line "skill" written as one document, you can partition it into body, scripts, references, and assets with a rule for each part, and defend the split by load timing.

## References

- [Agent Skills specification - directory structure](https://agentskills.io/specification.md)
- [skills/](../../skills/) - five working skills in the spec layout

## Previous and next

Previous: [01 Skills vs tools](01-skills-vs-tools-prompts-workflows.md). Next: [03 Skill metadata](03-skill-metadata.md).
