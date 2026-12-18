# Graduated autonomy

Module: 12-harness-engineering
Chapter: 03-graduated-autonomy
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Treat autonomy as a ladder, not a switch
- Bind autonomy levels to capability budgets and approval requirements
- Move a task up the ladder on evidence, not enthusiasm

## Prerequisites

- [02 Agent identity and least privilege](02-agent-identity-and-least-privilege.md) and [03 Agents in practice, chapter 04](../../03-agents-in-practice/04-human-in-the-loop.md)

## Why this matters

"Is the agent autonomous?" is a question with a number embedded in it. Autonomy has rungs: fully supervised, act-with-approval, act-and-report, act-freely-within-budget. The engineering task is deciding which rung a task occupies and enforcing that rung in the harness - because an agent on the wrong rung either burns human attention (too low) or burns the business (too high). The ladder is what makes autonomy a dial the organization can set deliberately.

## The ladder

```mermaid
flowchart TD
    L1["Rung 1: Propose only\nagent drafts, human executes\ntools: read-only"]
    L2["Rung 2: Act with approval\nagent executes after a gate\ndestructive tools gated"]
    L3["Rung 3: Act and report\ndestructive up to a cap\nlimits: per-task, per-day"]
    L4["Rung 4: Act freely within budget\nno per-action approval\nbudgets and rollback still bind"]
    L1 -->|evidence: evals pass, low risk| L2
    L2 -->|evidence: gate outcomes clean| L3
    L3 -->|evidence: caps never hit wrongly| L4
```

Each rung binds three things: the tool set (what may be called), the gates (what needs a human), and the budgets (what happens without asking). Promotion up the ladder requires evidence: eval results on the golden set, a clean approval-outcome record, and caps that were never hit in error. Demotion is the same process in reverse and must be fast - one bad week should move a task down a rung faster than a quarter of green weeks moved it up.

## What each rung enforces

- Rung 1: read-only grants in the registry. The agent proposes actions; the harness renders them to a human; nothing executes.
- Rung 2: the [approval gate](05-approval-gates.md) before destructive tools. Approval is structural - the tool call cannot execute until the gate clears, regardless of what the prompt says.
- Rung 3: caps in the harness - per-task and per-period limits on the destructive class (refund amounts, message sends). Within the cap, act and report; at the cap, gate.
- Rung 4: budgets replace gates. Steps, time, tokens, and spend caps from [chapter 08](08-execution-budgets.md); rollback and [compensating actions](12-checkpointing-recovery-and-compensating-actions.md) must exist for everything reversible the agent can do.

## Worked example

The repo's support-agent design runs refunds at rung 2: under the threshold with approval, and the [project 02](../../projects/02-customer-support-multi-agent/README.md) story is the canonical interview version. The demo harness runs the same shape: an `ApprovalGate` holds a destructive tool until a human decision arrives; the tests assert the tool does not execute without the approval event - the rung, proven.

## Common mistakes

- Autonomy by prompt ("you may act autonomously") - the rung exists in the harness or it does not exist.
- Promoting on capability instead of evidence: the model got better, so we skipped the gate. Model capability reduces error rates; it does not reduce the cost of the errors that remain.
- No demotion path. A ladder that only goes up is a cliff.

## Independent exercise

Place five tasks on the ladder: summarize a document, draft an email, send the email, issue a refund, delete records. For each, write the binding triple (tools, gates, budgets) and the promotion evidence you would require. If two tasks land on different rungs but have identical bindings, your ladder is decorative.

## Retrieval questions

1. What three things does each rung bind?
2. What evidence justifies promotion, and why is "the model improved" not it?
3. What replaces gates at rung 4, and what must exist for it?
4. Why must demotion be faster than promotion?

## Mastery checkpoint

You can assign any task to a rung with its binding triple, and name the evidence that would move it up and the incident that would move it down.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - the graduated-autonomy pattern
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - the approval gate, tested

## Previous and next

Previous: [02 Agent identity and least privilege](02-agent-identity-and-least-privilege.md). Next: [04 Task contracts and intent](04-task-contracts-and-intent.md).
