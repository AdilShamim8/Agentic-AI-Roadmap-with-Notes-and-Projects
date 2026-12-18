# Checkpointing, recovery, compensating actions

Module: 12-harness-engineering
Chapter: 12-checkpointing-recovery-and-compensating-actions
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Recover a run from its last safe boundary
- Write compensating actions for what was executed but is wrong
- State honestly which side effects cannot roll back

## Prerequisites

- [02 LangGraph core, chapter 02](../../02-langgraph-core/02-sequential-workflows.md) - the checkpointer mechanics
- [10 Runtime steering and cancellation](10-runtime-steering-and-cancellation.md)

## Why this matters

Runs fail: processes die, models time out, tools error, humans cancel. The harness's job is that failure is boring - the run resumes or winds down with a complete record and no surprise state. Checkpointing makes progress durable; recovery makes it resumable; compensating actions make the already-executed past survivable. The three categories you must never confuse: what restores automatically, what needs compensation, and what never comes back.

## The recovery sequence

```mermaid
flowchart TD
    F[Run fails] --> C{Checkpoint at boundary?}
    C -- yes --> R[Recover state from checkpoint\nreplay from boundary]
    C -- no --> N[Restart from task start\nwith contract re-issued]
    R --> I{Side effects before failure?}
    N --> I
    I -- none --> D[Done: resume]
    I -- compensable --> X[Run compensating actions\nthen resume or close]
    I -- non-compensable --> H[Surface executed list\nto a human]
```

Recovery discipline, in order:

1. Restore state from the last checkpoint - not from memory of what "probably" ran. The checkpoint is the boundary the [idempotency keys](09-tool-mediation.md) make safe: replayed calls deduplicate instead of double-executing.
2. Diff intent: was the task's purpose still being served at failure? A recovered run re-checks the contract; a task that drifted before the failure recovers into a fresh contract, not the drifted one.
3. Compensate the executed-but-wrong. Recovery is not only forward motion.
4. Report: what resumed, what compensated, what a human must handle.

## Compensating actions

A compensating action is the harness's undo for effects that already happened: the wrong email gets the correction follow-up; the wrong write gets the reversion record; the partially-batched job gets the completion marker. Rules that make them work:

- Written with the tool, not after the incident. Each destructive tool declares its compensation (or its non-compensability) when registered - the same registry entry as its grants and budget class.
- Idempotent themselves. A compensation that fails halfway and retries must not double-compensate.
- Visible to the affected party. The correction email is part of the compensation, not optional polish.

## The honest list: what cannot roll back

Some effects never undo: a payment settled, a record deleted where there is no archive, a message read by a human who acted on it. The harness's duty is not magic - it is that these are known in advance. Every tool registry entry carries the class: read (trivially safe), compensable, or irreversible. An irreversible tool gets the strictest treatment upstream: the highest rung's approval, the tightest budget, the loudest logging. The demo harness models all three classes, and its tests assert that cancelling an irreversible action surfaces the executed list rather than pretending to undo.

## Common mistakes

- Recovery without idempotency: the replay double-executes the side effect that was in flight when the run died - the incident that pays for the missing key.
- Compensation by afterthought: the incident team inventing the correction email's wording under pressure. Compensations are pre-written with the tool.
- The class list nobody wrote: irreversible actions discovered during the incident. The list is a prerequisite for launching the tool, not a postmortem artifact.

## Independent exercise

For the "email customers a refund summary" task: write the three tool classes, each tool's compensation (or irreversibility), the recovery sequence after a crash mid-send, and the customer-facing message a compensation sends. Then check: which of your last week's real deployments shipped an irreversible tool with no class label?

## Retrieval questions

1. What is the recovery sequence, in order, and why does the contract get re-checked?
2. What three rules make compensating actions work?
3. What are the three tool classes, and which treatment does the irreversible class get upstream?
4. Why must the class list exist before launch?

## Mastery checkpoint

You can take any task, classify every effect it can produce, write the compensation or irreversibility for each, and walk through a mid-run crash recovery on a whiteboard without hand-waving.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - recovery and compensation patterns
- [08 Production, chapter 04](../../08-production/04-checkpointing-and-durability.md) - durable state mechanics
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - checkpoint recovery with the three classes, tested

## Previous and next

Previous: [11 Audit logging and traces](11-audit-logging-and-traces.md). Next: [13 Failure isolation and fleets](13-failure-isolation-and-fleets.md).
