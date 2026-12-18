# 06 - Production-readiness assessment

Status: beta | Time: 60 minutes | Open-everything: a checklist run against a real (or rehearsed) system

This assessment converts the production module into a launch review. Run it against any agent you have built - a portfolio project from this repository works. Answer each line with yes, no, or N/A-with-reason. Any "no" on a critical line (marked C) blocks launch in the simulation.

## The checklist

### Correctness and evaluation

1. (C) A golden set exists, is sourced from real or realistic traffic, and the current score is recorded.
2. (C) The regression gate runs in CI and blocks.
3. Refusal behavior is tested (the system says "no coverage" rather than confabulating).
4. A trajectory check exists for every gated action.

### Reliability

5. (C) The step budget exists and its exhaustion behavior is designed (not improvised).
6. Tool-layer retries are bounded and back off; semantic errors route to the model.
7. (C) Destructive actions are idempotent or compensable, and the class list is written down.
8. Checkpointing is durable (survives restart), and replay is safe because of the idempotency keys.

### Security

9. (C) Every tool call passes a grant check in a registry - deny by default.
10. (C) Untrusted content is tiered: retrieved text never authorizes.
11. Secrets are nowhere in code, context, or traces.
12. The injection canary test exists and passes in CI.

### Operations

13. The two day-one alerts are defined: tool-error rate and escalation/refusal anomaly.
14. A runbook entry exists that an on-call could execute: symptom table, first three commands, escalation path.
15. Rollback: the previous version can be restored in minutes, and state migrations are additive.
16. Cost per request is measured, and the top cost family has a tiering plan.

## Scoring

The rubric applies with dimension mapping: lines 1-4 are evaluation, 5-8 reliability/implementation, 9-12 security, 13-16 architecture/operations. A critical "no" caps at 49 in the simulation - and in real life it is the launch conversation you just rehearsed.

## Self-scoring

Run the checklist, then read the pattern in your answers: clusters of "no" in one section name the module to revisit. All "no"s scattered means the system is early; all "no"s in one dimension means you know exactly what to build next - that is the assessment working.
