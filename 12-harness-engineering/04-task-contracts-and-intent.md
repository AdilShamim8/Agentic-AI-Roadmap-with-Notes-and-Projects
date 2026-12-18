# Task contracts and intent

Module: 12-harness-engineering
Chapter: 04-task-contracts-and-intent
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Write a task contract: what the agent was asked to do, with what scope
- Use declared intent as an authorization boundary
- Detect contract drift mid-run and act on it

## Prerequisites

- [03 Graduated autonomy](03-graduated-autonomy.md)

## Why this matters

Grants answer "what may this task touch" but not "what was this task for." The contract does. Without one, an agent that starts as "summarize this customer's orders" can drift into "and fix their billing address" within the same run - inside its tool grants, outside its purpose. The contract makes purpose checkable: every tool call is compared not just against permissions but against the declared intent, and drift is a harness event, not a vibes judgment.

## The contract

A task contract is a small, structured declaration the harness holds:

- Purpose: one sentence, in the user's words, of what this run is for.
- Scope: the entities it covers - the tenant, the order, the document.
- Actions: the verb classes it may perform (read, draft, propose) - the rung's binding triple from chapter 03, restated for this task.
- Boundaries: explicit non-goals ("does not modify records", "does not contact the customer").
- Success: how the run ends - the artifact or state that counts as done.

The contract is written at task creation, by the requester or the requesting system, and the harness carries it alongside the grants. In the demo harness, each run takes a contract, and the trace's first event is the contract itself - the run's purpose is on the record before anything executes.

## Intent as an authorization boundary

The two-layer check on every tool call:

1. Permission layer: does the task's grant allow this tool, with these arguments, in this scope? (chapter 02)
2. Intent layer: is this call in service of the declared purpose? The mechanical version: each tool is tagged with verb classes (read, write, communicate, spend), the contract declares which classes this task may use, and a call outside the declared classes is drift - blocked or escalated even when permission would allow it.

The mechanical version is deliberately conservative: it will flag a legitimately helpful action ("the agent noticed a broken address and fixed it") as drift. That is correct behavior. Helpfulness outside the contract is a new task, and new tasks get new contracts - that is the whole point of the boundary. A system that lets the current run expand its own purpose has no purpose boundary at all.

## Drift detection

Drift is detected at the moment of the call, and the harness has three responses, in escalating order:

- Warn: log the drift, execute, surface it in the report. For read-class actions at low rungs.
- Block: refuse the call, tell the agent the declared purpose does not include this action, and log. The default for write-class drift.
- Halt: stop the run and surface to a human. For repeated drift after a block, or any drift on the destructive class.

## Common mistakes

- The contract as documentation - written for the auditors, never checked by the harness. A contract that does not gate calls is a biography, not a boundary.
- Purpose written so broadly it cannot drift ("help the customer"). If every action is in-contract, the layer is decoration.
- No drift event in the trace. Undetected drift is not absent drift - it is invisible drift, discovered in the incident review.

## Independent exercise

Write the contract for "check this CSV for problems and organize my sources" (the two skills from module 11 composed). Then list the tool classes each phase may use, and mark where a drift event should fire: what if, mid-audit, the agent decides to email the dataset owner? Write the harness response for each phase.

## Retrieval questions

1. What five fields make up a task contract?
2. What are the two layers of the per-call check?
3. What are the three drift responses, and when does each apply?
4. Why is "helpfulness outside the contract" a new task rather than good behavior?

## Mastery checkpoint

You can write a contract tight enough to be checkable, and point to the harness line that turns drift into an event.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - intent as an authorization boundary
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - contracts carried per run, drift flagged in the trace

## Previous and next

Previous: [03 Graduated autonomy](03-graduated-autonomy.md). Next: [05 Approval gates](05-approval-gates.md).
