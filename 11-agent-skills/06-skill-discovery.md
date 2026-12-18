# Skill discovery

Module: 11-agent-skills
Chapter: 06-skill-discovery
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Implement discovery: scan a skills directory, parse frontmatter, build the index
- Validate at discovery time, not at activation time
- Decide what a runtime does with invalid skills it finds

## Prerequisites

- [05 Progressive disclosure](05-progressive-disclosure.md)

## Why this matters

Discovery is the runtime's boot process for expertise: walk the registry directory, read each `SKILL.md`'s frontmatter, and hold name-plus-description for every valid skill. Doing it right means two properties hold for the rest of the session: the index is complete (no skill invisible because it failed silently), and it is cheap (metadata only, per the disclosure stages). Everything downstream - activation, selection, execution - inherits the index's quality.

## The scan, concretely

The runtime in this repository implements it in a few moves ([examples/skill_runtime_demo.py](../../examples/skill_runtime_demo.py)):

1. For each subdirectory of the skills root, look for `SKILL.md`. Missing file: the directory is not a skill; log it and continue.
2. Split the YAML frontmatter from the Markdown body. Malformed YAML: validation failure.
3. Validate against the spec rules: name pattern and length, name equals directory name, description present and within 1,024 characters, metadata values are strings.
4. Keep `{name, description, path, metadata}` in the index. The body is deliberately NOT read yet - stage 2 does that.

```mermaid
flowchart TD
    D[Skills root] --> L["for each subdirectory"]
    L --> F{"SKILL.md present?"}
    F -- no --> S1[skip and log]
    F -- yes --> P[parse frontmatter]
    P --> V{valid?}
    V -- no --> S2[reject with named error]
    V -- yes --> I[add to index: name, description, path]
```

## Validation policy: reject loudly, not quietly

The interesting design decision is what happens to an invalid skill. Three options:

- Skip silently. Worst: the skill's owner believes it is deployed; nothing ever activates it.
- Load it anyway, best-effort. Also bad: a skill named `Data_Auditor` in a directory named `dataset-quality-auditor` has two identities; runtimes disagree about which they saw.
- Reject with a named error, at discovery. Correct: the failure surfaces at boot (or in CI, if the scan runs there), with the rule that failed. This is why the reference validator exists - invalid skills should break builds, not afternoons.

The runtime here rejects with the specific rule in the error ("name must match directory"), and its test suite includes deliberately malformed skills that must be rejected. That is the pattern to copy: validation is a tested behavior, not a hope.

## Common mistakes

- Loading bodies during discovery "because they are small". Stage discipline collapsed at boot; forty skills at 2,000 tokens each is a dead context window.
- Case-insensitive name matching. The spec is explicit: lowercase only. A lenient runtime splits from every strict one.
- No logging of skipped directories. The invisible skill problem again - discovery failures must be observable.

## Independent exercise

Point the runtime's discovery at a copy of [skills/](../../skills/) with one skill broken on purpose (rename the directory, keep the frontmatter). Predict the index size before running, then check the error message names the rule that failed. Restore, and note what you would add to CI so this breakage can never deploy.

## Retrieval questions

1. What four fields does the index keep per skill, and what does it deliberately not read?
2. Why is silent skipping the worst policy for invalid skills?
3. Which name rule do lenient runtimes break, and what ambiguity does that create?
4. Where should discovery validation run besides boot?

## Mastery checkpoint

You can implement a spec-validated discovery scan from memory, and defend the reject-loudly policy with the invisible-skill failure story.

## References

- [Agent Skills specification](https://agentskills.io/specification.md) - validation rules implemented here
- [examples/skill_runtime_demo.py](../../examples/skill_runtime_demo.py) - the scan, tested

## Previous and next

Previous: [05 Progressive disclosure](05-progressive-disclosure.md). Next: [07 Skill activation](07-skill-activation.md).
