# Writing skill instructions

Module: 11-agent-skills
Chapter: 04-writing-skill-instructions
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Write a SKILL.md body an agent can execute without guessing
- Structure procedures so each step is checkable
- Use the three content moves that make instructions robust: steps, examples, edge cases

## Prerequisites

- [03 Skill metadata](03-skill-metadata.md)

## Why this matters

A skill body is instructions for a non-human reader that will follow them literally, in whatever context the request arrived with. The craft is different from writing for humans: humans interpolate and forgive; agents follow exactly what is written and improvise the rest. Most skill failures are body failures - the metadata routed correctly, and the instructions did not survive contact with a slightly different request than the author imagined.

## The structure that works

The specification recommends three sections, and the skills in this repository follow them:

1. Step-by-step instructions. Numbered, imperative, one action per step. Each step states its own completion check where the outcome matters ("stop if the script reports zero rows").
2. Examples of inputs and outputs. At least one concrete before-and-after pair. An agent that has seen an example output will produce that shape; one that has not will invent one.
3. Common edge cases. The failures you can predict ("missing file", "empty CSV", "ambiguous request") with the required response for each - usually: state the limitation and ask, rather than guess.

## Worked example: steps written twice

Weak version, from a hypothetical data-auditing skill:

> Look at the dataset and check that it is good. Fix any problems you find and write up the results.

Nothing is checkable: "good" is undefined, "fix" contradicts an auditor's role, and "write up" has no shape. An agent reading this improvises all three - differently each time.

Strong version, condensed from the real [dataset-quality-auditor](../../skills/dataset-quality-auditor/SKILL.md):

> 1. Confirm the file exists and is readable; if not, say so and stop.
> 2. Run `scripts/audit_dataset.py <file>`; read its JSON report.
> 3. Grade severity using the rubric: blocker = any schema violation; warning = empties or duplicates above 1 percent; info = everything else.
> 4. Report findings as a list ordered by severity. Do not modify the file. If asked to fix, say the skill audits only and stop.

Every step is one action, has a decision rule, and the scope boundary ("do not modify") is explicit. That last line is the difference between an auditor and an accidental mutator.

## The four writing rules

1. Imperative and singular. One verb, one object, per step. Compound steps hide branch points.
2. Name the files. "Run scripts/audit_dataset.py" - never "run the audit script"; the agent resolves exact paths, not descriptions of paths.
3. Bound the scope. What the skill does NOT do is as load-bearing as what it does, because the model will otherwise extrapolate helpfully.
4. Terminate explicitly. Every path ends somewhere: a report, a question, a refusal. An instruction set with no exit for the failure case produces a loop or an invention.

## Common mistakes

- Prose paragraphs where steps belong. The model will extract its own steps, differently each run.
- Explaining why before what. Motivation belongs in a reference file; the body is a procedure.
- Assuming the reader has the context the author had. The body loads into a context you did not design; it must be self-contained.
- Leaving the judgment calls to the model where a rule would do ("use a reasonable threshold" - which threshold?).

## Independent exercise

Write the body for a hypothetical `csv-column-renamer` skill: five steps, one input-output example, three edge cases, one explicit scope boundary. Then hand it to the harshest test available - a colleague reading only the body, without the frontmatter - and have them execute it on a real CSV. Every question they ask is a step you under-specified.

## Retrieval questions

1. What are the three recommended body sections, and what does each prevent?
2. Why must scope boundaries ("does not do X") be explicit in the body?
3. What happens when a failure path has no written exit?
4. Why are exact file paths required rather than descriptive references?

## Mastery checkpoint

A user can execute your skill body, cold, without asking you a single clarifying question - and the agent version of that user behaves the same way.

## References

- [Agent Skills specification - body content](https://agentskills.io/specification.md)
- [skills/structured-report-validator/SKILL.md](../../skills/structured-report-validator/SKILL.md) - a body written to these rules

## Previous and next

Previous: [03 Skill metadata](03-skill-metadata.md). Next: [05 Progressive disclosure](05-progressive-disclosure.md).
