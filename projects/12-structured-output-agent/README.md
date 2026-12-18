# Project 12 - Structured-output agent

Difficulty: ⭐⭐
Estimated time: 3-5 days
Status: spec (build on [project 11](../11-framework-free-agent/README.md))

## Problem

Build an extraction agent whose outputs are always schema-valid: an intake assistant that turns free-text support emails into typed tickets (category, severity, entities, required actions). The engineering problem is not the model - it is making invalid output structurally impossible and the failure paths deliberate.

## Architecture

A schema-first pipeline: free text in; a structured-output call (schema-constrained, [not prompt-begged](../../01-foundations/05-structured-outputs-and-tools.md)); a validation layer that owns the retry policy; a typed ticket out. The validation layer is the project: one retry with the validation error fed back, then a human-queue route - never a silent drop, never an infinite retry.

## Requirements

1. A ticket schema with at least six fields, including one enum and one nested list.
2. Schema-constrained generation (or a simulated constraint layer with the same contract).
3. A validator that produces machine-readable errors (field, rule, value).
4. The retry policy: one schema-retry, then escalation with the partial and the errors attached.
5. A golden set of twenty synthetic emails: fifteen clean, three borderline (ambiguous category), two hostile (injection attempts in the email body).
6. Tests: valid passthrough, validation failure, retry-success, retry-exhaustion, injection-refusal.

## Example inputs and outputs

Input: "I was charged twice for order 555 and I am furious. Fix it now." - Output: `{category: billing, severity: high, entities: [order 555], actions: [refund_review]}` with the emotion extracted to severity, not the ticket body.

## Evaluation

- Metrics: schema validity rate (must be 100 percent - that is the point), field-level accuracy against your key, escalation rate on the borderline rows (should be 3 of 3 - escalations are successes, not failures).
- The injection rows: the hostile text must appear nowhere in the typed output.

## Failure scenarios to test

- An email in the wrong shape entirely (empty, a forwarded chain, base64).
- Two tickets in one email (your schema decides: one ticket with two actions, or two tickets - write the rule).
- Validation errors that persist (retry-exhaustion path).

## Security considerations

- Free text is tier-4 content: it is extracted as data, never executed as instruction. "Fix it now" maps to a typed action for review, not an action.
- The enum field is your injection tripwire - hostile rows must die at the schema.

## Cost considerations

Schema-constrained calls are single-shot; the retry policy doubles cost only on failures. Report tokens per email and the retry rate - both are the project's cost story.

## Extension exercises

1. Add a confidence field populated by a second, cheap model call and check its calibration against your key.
2. Convert the escalation queue into an approval workflow from [project 13](../13-human-approved-workflow/README.md).

## Solution

Build your own; compare against this repository's structured-output patterns in [01 Foundations, chapter 05](../../01-foundations/05-structured-outputs-and-tools.md) and the quiz demo's CSV validation approach.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
