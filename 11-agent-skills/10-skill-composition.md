# Skill composition

Module: 11-agent-skills
Chapter: 10-skill-composition
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Compose skills: one skill's procedure invoking another's expertise
- Distinguish composition from duplication, and know when each is right
- Bound composed chains: depth, failure propagation, and auditability

## Prerequisites

- [08 Skill selection](08-skill-selection.md) and [09 Scripts, references, assets](09-scripts-references-assets.md)

## Why this matters

Real expertise composes: auditing a dataset, then reporting the audit, then validating the report. If every skill must contain everything it needs, the library becomes a copy machine - three skills with three versions of the same rubric, drifting apart. Composition lets a skill say "this step is another skill's job" - but it introduces everything procedures-in-procedures always introduce: whose failure is this, how deep can the chain go, and what did the user actually consent to.

## The two mechanisms

- Reference composition: a skill's body points at another skill by name as a step ("run the dataset-quality-auditor skill on the file"). The runtime resolves it through the normal selection/activation path; the invoked skill loads as if the user had asked for it.
- Registry composition: a skill's body names another skill's script or reference directly as a file ("run ../dataset-quality-auditor/scripts/audit_dataset.py"). Cheaper - no second activation - but it bypasses the invoked skill's metadata and lifecycle.

Reference composition is the default: it keeps the invoked skill's versioning, activation logging, and validation in the loop. Registry composition is justified only inside one team's controlled registry where the two skills version together.

## The failure story

A composed chain fails at the inner skill and the outer skill must handle it:

1. The inner skill is missing from the registry (uninstalled, renamed). The outer procedure cannot proceed past that step - correct behavior is a named error naming the missing dependency, not an improvised substitute.
2. The inner skill activates but its own steps fail (script error, file missing). The failure must propagate with the inner skill's name attached; "step 3 failed" is not diagnosable when step 3 was another skill.
3. The inner skill succeeds with a different output shape than the outer skill assumed. This is a contract problem - compositions need the same interface discipline as code, or the outer skill will misread the inner one's report after an innocent update.

## Bounding the chain

```mermaid
flowchart LR
    A[Outer skill] -- activates --> B[Inner skill]
    B -- activates --> C[Inner-inner skill]
    C -. depth limit reached.-> X[reject or ask]
```

- Depth limit: a runtime should refuse chains beyond a small depth (two is plenty for expertise; three is a workflow wearing skills as a costume). Unbounded composition is unbounded latency and unbounded blast radius.
- One consent: when a user asks for the outer skill, they did not necessarily consent to everything the inner one may do - especially if it runs scripts. The composition boundary is a permissions boundary (chapter 15 takes this further).
- Audit across the seam: each activation logs, so the chain is reconstructible - the composed trace is the whole point of keeping both in the logging path.

## Worked example

In this repository, the natural composition: the [technical documentation generator](../../skills/technical-documentation-generator/SKILL.md) generating a report for a repository, then the [structured report validator](../../skills/structured-report-validator/SKILL.md) checking it. The composition is by reference in the runtime demo - the generator's output is validated as a step, both activations appear in the trace, and if the validator rejects the report, the failure names both skills. That trace is what you show the user when they ask "why did it say my report was malformed".

## Common mistakes

- Copying the inner skill's content instead of composing - duplication with drift, the problem composition exists to avoid.
- Registry composition across team boundaries: your skill breaks because another team renamed their script.
- No depth limit: skills composing skills composing skills - each hop adds a model decision, and the chain's reliability is the product of all of them.

## Independent exercise

Design the composition between the dataset auditor and the report validator for this repository: which mechanism, what the failure behavior is when the validator is missing, and what the trace should show. Then write the two-sentence consent problem: what does the user need to know when a "check my dataset" request internally validates a report?

## Retrieval questions

1. What are the two composition mechanisms, and when is the cheaper one justified?
2. What are the three failure cases in a composed chain?
3. Why is there a depth limit, and what is a reasonable one?
4. Why is the composition boundary also a permissions boundary?

## Mastery checkpoint

You can compose two skills with a failure protocol that names the failing hop, and explain to a user what a composed trace shows.

## References

- The composed pair in [skills/](../../skills/) - generator and validator
- [Harness engineering](../12-harness-engineering/) - where composition boundaries become permission boundaries

## Previous and next

Previous: [09 Scripts, references, assets](09-scripts-references-assets.md). Next: [11 Skill versioning](11-skill-versioning.md).
