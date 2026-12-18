# Audit logging and traces

Module: 12-harness-engineering
Chapter: 11-audit-logging-and-traces
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Build the execution trace as the system's source of truth
- Log decisions, not just actions - allows, denies, and holds
- Answer the four incident questions from the log alone

## Prerequisites

- [06 Evals and observability, chapter 05](../../06-evals-and-observability/05-langsmith-tracing.md) - the tracing substrate this chapter governs

## Why this matters

When something goes wrong, the questions come fast: what did the agent do, why did it do it, what did it read, and who let it? A harness without a decision log answers these with archaeology. The audit trace is the harness writing its own history as it decides - every proposal, every check, every allow and deny - so that the questions have answers with timestamps.

## The trace's shape

One event per decision, a uniform schema:

| Field | Meaning |
|---|---|
| run id | which task, which contract |
| step | where in the run |
| event | proposed / allowed / denied / held / executed / cancelled / compensated |
| detail | the tool, the arguments (redacted), the reason |
| authority | which policy or grant decided |

Three properties make the trace load-bearing rather than decorative:

1. Decisions, not just outcomes. "Tool executed" is half the story; "tool allowed under grant X at step 4, after the argument was redacted" is the story. The denial events are as important as the executions - they are the harness working.
2. Redaction at write time. The trace must never become the leak: secrets and PII are stripped as the event is composed, not by a later scrub of stored logs.
3. Queryability. The trace is the data source for the incident ("what did run 8812 do at 02:14"), the eval pipeline (trajectory evals read traces), and the audit ("show me every refund approval this month"). One schema serves all three.

## The four incident questions

A trace is complete when it answers, without a human having to reconstruct anything:

1. What did it do? - the executed and compensated events, in order.
2. Why did it do it? - the context items at the decision step, with their provenance tiers (chapter 06).
3. What did it read? - the tier-marked reads, so injection forensics can find which item carried the malicious instruction.
4. Who let it? - the authority chain: grant, contract, approval identity if gated.

If your trace cannot answer all four, the gap tells you which event you are not logging. The demo harness's `ExecutionTrace` records every registry decision with its authority string, and its tests read the trace to assert behavior - the trace is good enough to test against, which is the quality bar.

## Common mistakes

- The action log without the decision log: what ran, never what was refused or why - the working half of the harness invisible.
- Trace as debug output: verbose, unstructured, off in production. The trace is a production system with a schema, not a print statement.
- No link from trace to memory: a poisoned memory write (chapter 07) must be findable from the incident - the ledger entry and the trace event share the run id.

## Independent exercise

Take the last agent bug you experienced (or invent: the agent emailed the wrong customer). Write the four answers you would need, then design the trace events that produce them. Which event does your current logging already capture? Which one is missing? That gap is the next hour of your engineering.

## Retrieval questions

1. What are the seven event types, and why are denials as important as executions?
2. What are the two redaction rules?
3. What are the four incident questions?
4. Which three consumers read the trace, and why one schema for all?

## Mastery checkpoint

Your system's trace answers the four incident questions from the log alone - and you have personally run that check on a real (or rehearsed) incident.

## References

- [06 Evals and observability](../../06-evals-and-observability/) - the tracing substrate
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - the decision trace, tested against

## Previous and next

Previous: [10 Runtime steering and cancellation](10-runtime-steering-and-cancellation.md). Next: [12 Checkpointing, recovery, compensating actions](12-checkpointing-recovery-and-compensating-actions.md).
