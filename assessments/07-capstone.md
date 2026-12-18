# 07 - The capstone

Status: beta | Time: 2-3 weeks | Rubric-scored: yes - the full rubric, the full curriculum

The final assessment: build one system that uses the whole stack, and present it. The capstone is a rehearsal for both halves of the job - the engineering and the defense of the engineering.

## The brief

Choose one, or propose your own equivalent (equivalence = it forces all seven requirements below):

A. Policy-answer assistant with action requests: employees ask policy questions (skills + retrieval) and request actions (gated tools); every action routes through the harness.

B. Research-and-report pipeline: a research agent with budgeted iteration, source organization (a skill), report generation (a skill), and report validation (a skill) - composed and governed.

C. Multi-tenant support agent: two synthetic tenants, tenant-scoped tools, gated refunds, per-tenant memory with a governed write path, and a canary suite for injection.

## The seven requirements

Every capstone, whatever the brief, must have:

1. A harness-protected agent: grants, contracts, at least one approval gate, budgets - the module 12 controls, real ones, not decorative.
2. At least two skills in the [spec format](../11-agent-skills/), selected and activated through a runtime you can explain line by line.
3. A measurement: a golden set (ten rows is enough), an evaluator, a baseline number, and a CI gate.
4. A security posture: tier-marked context, an injection canary test, and the [production-readiness checklist](06-production-readiness.md) run honestly.
5. Durable state: checkpointed, with idempotency making replay safe.
6. A runbook: the on-call entry, the two day-one alerts, the rollback path.
7. The presentation: a 10-minute walkthrough in the shape of the [interview module's project stories](../10-interview-preparation/15-project-stories.md) - problem, decision with a rejected alternative, the number, the failure mode story.

## Submission shape

- A repository or directory with a README that runs it keyless in under five minutes.
- The seven requirements as seven sections, each pointing at the code that satisfies it.
- The rubric self-score, written, before you invite anyone else's.

## Grader notes

The capstone scores full-rubric: 25 conceptual (the walkthrough's decision language), 30 implementation (runs keyless, edges handled), 15 architecture (the grant table and the rejected alternative), 15 evaluation (the measurement exists and is honest about its baseline), 15 security (the canary passes, the checklist's critical lines are yes).

The common failure is not weak engineering - it is requirement 7 skipped or rushed. Rehearse the presentation; it is the part of the job you are being hired for as much as the code.

## On completion

If the capstone clears 80 with no caps: the curriculum is behind you. The [interview module](../10-interview-preparation/) turns what you just built into offers - start its four-week sprint with this capstone as your primary story.
