# Scripts, references, and assets

Module: 11-agent-skills
Chapter: 09-scripts-references-assets
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Decide correctly between body instruction, script, reference, and asset
- Write skill scripts to their contract: self-contained, safe to run, useful output
- Version and cite supporting files so the body cannot drift from them

## Prerequisites

- [02 Skill directory structure](02-skill-directory-structure.md) and [04 Writing skill instructions](04-writing-skill-instructions.md)

## Why this matters

The three optional directories are where the sizing discipline of chapter 02 becomes real. Every byte in a skill lives somewhere on purpose: executed (scripts), read on demand (references), or used as material (assets). Skills that misplace their content - a deterministic check pasted as prose, a template buried in a reference - work in demos and fail in production, where token budgets and maintenance collide.

## The decision rule

For any piece of content, ask in order:

1. Must the agent read it every time this skill runs? Body.
2. Is it deterministic - the same input, the same output, every time? Script. Never make an agent re-derive what code computes.
3. Is it detailed knowledge the agent needs only sometimes, on demand? Reference.
4. Is it material the agent fills in, hands over, or returns untouched? Asset.

## Scripts: the contract

A skill script is executable code the agent runs as a step. Its contract, learned from hard experience across the ecosystem:

- Self-contained: declare nothing outside the standard library unless the skill's `compatibility` field says so. A script with a missing dependency fails at the worst moment - mid-procedure, in front of a user.
- Deterministic arguments in, report out: the script takes explicit arguments and prints or writes a structured result the agent reads (JSON or a stable text format). No interactive prompts.
- Errors as output, not traces: a missing file or malformed input produces a readable error the agent can act on ("Error: file has no header row"), not a stack trace the agent must parse.
- Safe by construction: it touches its arguments and temporary files only. A skill script that deletes, writes outside its working directory, or calls the network is a supply-chain problem wearing a helper's clothes (chapter 15).

The repository's [audit_dataset.py](../../skills/dataset-quality-auditor/scripts/audit_dataset.py) follows the contract: standard library only, one file argument, JSON report on stdout, and structured errors for malformed input.

## References: the load discipline

References are the stage-3 bulk. Rules that matter:

- One topic per file, named for the topic (`severity-rubric.md`, not `notes2.md`) - the body links exactly what it needs.
- Loaded whole: references are read in full when opened, so the smallest unit that answers the need is the right size.
- The body must stand alone without them for the normal path; references deepen judgment, they are not missing steps.

## Assets: the material rule

Assets are consumed, not read: a report template the agent fills in, a schema it validates against, a lookup table. The body instructs on their use; the asset itself is passed through. The rule: if the agent needs to understand it, it is a reference; if it needs to use it, it is an asset.

## Worked example

The [technical documentation generator](../../skills/technical-documentation-generator/SKILL.md) uses all three correctly: the body carries the writing procedure; `assets/report-template.md` is the fill-in skeleton the output must match; `references/style-rules.md` holds the formatting detail loaded only when the writer hits an ambiguous case. The template could have been inline in the body - and then every edit to the template would change every activation's context cost, and the git history would entangle procedure changes with template changes.

## Common mistakes

- The scriptless skill: deterministic checks written as body prose the agent re-executes by reading - slower, costlier, and wrong at the edges.
- Reference sprawl: fifteen files with no naming discipline; the agent guesses, opens three, burns stage-3 budget.
- Assets treated as documentation and read fully into context when they were meant to be passed through.

## Independent exercise

Audit one of this repository's five skills against the four-question decision rule. Move one piece of content to a different location and write down the two costs that change (token cost per activation, maintenance cost per change). Move it back.

## Retrieval questions

1. State the four-question decision rule in order.
2. What are the four clauses of the script contract?
3. When is a file a reference rather than an asset?
4. Why does a template belong in assets rather than the body?

## Mastery checkpoint

Given a skill and a highlighted sentence, you can name where it belongs and what changes - load timing, cost, maintenance - if it lives in each of the other three places.

## References

- [Agent Skills specification - optional directories](https://agentskills.io/specification.md)
- The five [example skills](../../skills/) - each exercising the full layout

## Previous and next

Previous: [08 Skill selection](08-skill-selection.md). Next: [10 Skill composition](10-skill-composition.md).
