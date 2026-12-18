# Skill evaluation

Module: 11-agent-skills
Chapter: 14-skill-evaluation
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Evaluate a skills system at both levels: activation and execution
- Build an activation golden set the way you build any golden set
- Detect description drift and procedure regression

## Prerequisites

- [06 Evals and observability](../../06-evals-and-observability/) - this chapter applies that discipline to skills

## Why this matters

A skills system fails in two distinct ways, and they need different measurements. Activation failures are routing failures: the wrong skill, several skills, or none. Execution failures are procedure failures: the right skill loaded and its steps produced the wrong output. Teams that measure only outputs cannot tell a routing bug from a procedure bug; teams that measure only routing cannot tell that the right skill's rubric changed the reports. Evaluate both, separately.

## The activation golden set

Same recipe as any golden set, applied to selection (chapter 08):

- Rows: request, expected skill (or expected none).
- Source: real requests, not invented ones - your users' phrasing, your tickets, your paraphrases.
- Coverage: per skill, at least three requests that should select it and two near-misses that should not (the neighboring skill's territory, and no-skill territory).
- Gate: selection accuracy over the set, blocked in CI. The near-misses are the rows that catch the overlap bugs.

This repository's runtime ships a small activation set in its tests: requests for the auditor, the organizer, the reviewer, and the no-match case. That is the minimum shape - a team registry's set is the same thing with traffic-sourced rows.

## The execution eval

For each skill, an execution set: input, expected output properties. Not full text matches - properties, because skill outputs are usually reports with structure:

- The dataset auditor: does the report grade the known-bad fixture as blocker?
- The report validator: does it reject the malformed fixture with the right error class?
- The documentation generator: does the output match the template's section skeleton?

The fixture pattern: one good input, one bad input, one edge input per skill, committed alongside the skill. The eval runs the skill's own procedure against them - in this repository, the tests run the bundled scripts on fixture files and assert on the JSON reports.

## The two drift problems

1. Description drift: the skill's procedure evolved; the description still routes the old traffic. Symptom: activation accuracy falls on rows that used to pass. The eval catches it; the fix is a description edit, and the near-miss rows keep the fix honest.
2. Procedure regression: a wording change in the body changed behavior - for a literal reader, a rephrased step is a new step. Symptom: execution evals fail with no code change. The fix discipline from chapter 11 applies: that is what version bumps are for.

## Worked example

The runtime's test suite is the executable version of this chapter: activation rows assert selected skills, no-match rows assert refusals to force selection, malformed-skill fixtures assert rejection, and script fixtures assert report contents. It is a small eval suite wearing a unit-test costume - which is exactly what a skills CI gate should look like before it grows a golden-set CSV.

## Common mistakes

- Evaluating skills only by "does it feel smarter" - no row, no gate, no protection.
- No near-miss rows: the set passes while the top-two skills overlap silently on real traffic.
- Evaluating with a live model only: activation evals can and should run keyless and deterministic, like the rest of this repository's CI.

## Independent exercise

Write the activation golden set for a six-skill registry of your own design (invent two skills beyond the five here): two rows per skill, one near-miss per skill, three no-match rows. Mark which rows would fail first if two descriptions overlapped, and explain why those rows are the canaries.

## Retrieval questions

1. What are the two failure levels, and why do they need different measurements?
2. What are the three row types in an activation set, and what does each catch?
3. What are the symptoms of description drift versus procedure regression?
4. Why assert on output properties rather than full text?

## Mastery checkpoint

You can build a keyless activation-and-execution eval suite for a skills registry, and read a failure to say which level broke.

## References

- [Golden datasets](../../06-evals-and-observability/02-golden-datasets.md) - the recipe applied here
- [examples/tests/test_skill_runtime.py](../../examples/tests/test_skill_runtime.py) - the executable version

## Previous and next

Previous: [13 Skill portability](13-skill-portability.md). Next: [15 Skill security](15-skill-security.md).
