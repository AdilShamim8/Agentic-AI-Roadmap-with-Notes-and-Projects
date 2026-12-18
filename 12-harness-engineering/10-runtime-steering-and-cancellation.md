# Runtime steering and cancellation

Module: 12-harness-engineering
Chapter: 10-runtime-steering-and-cancellation
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Intervene in a running agent: observe, warn, pause, stop
- Implement cancellation that actually stops side effects
- Use expiring policy overlays to steer without redeploying

## Prerequisites

- [08 Execution budgets](08-execution-budgets.md) and [09 Tool mediation](09-tool-mediation.md)

## Why this matters

Everything so far governs what may happen. This chapter governs what is happening: an on-call engineer watching a run misbehave needs verbs - pause it, stop it, kill it, steer it. An agent system without intervention verbs has exactly one response to a live incident: wait, or shut down the whole service. Steering is the difference between a controlled system and a launched one.

## The intervention verbs

- Observe: read the live trace. The [audit log](11-audit-logging-and-traces.md) is steering's eyes; without it, every intervention is a guess.
- Warn: annotate a run - the operator flags it, the agent's next step sees the annotation ("a human is watching; the last tool call was wrong"). Cheap, reversible, often enough.
- Pause: hold the run at the next boundary - the next tool proposal or the next step. The harness holds pending proposals without executing them; nothing is lost, nothing continues.
- Block: a scoped stop - refuse one tool (or one tool class) for this run or this tenant, and let the rest proceed. The surgical instrument.
- Cancel: stop the run now. Side effects in flight are handled by the cancellation contract (below).
- Quarantine: cancel plus isolation - the run's outputs and memory writes are held pending review. For suspected compromise, covered in [module 13](../../13-agent-security/).

## Cancellation that actually stops things

Stopping the loop is easy; the hard question is what happens to the work already done. The cancellation contract, per tool:

1. Non-destructive tools (reads, drafts): cancel is trivially clean - drop the pending work.
2. Destructive but compensable tools (sends, writes): cancel triggers [compensating actions](12-checkpointing-recovery-and-compensating-actions.md) - the send that already went out gets a follow-up correction, the write gets an undo record.
3. Non-compensable tools (payments, deletions): cancel stops future calls, and the run surfaces a clear "already executed, cannot be undone" list. The harness must know which tools are in this class before the run starts - discovering it during cancellation is how incidents compound.

The demo harness implements pause-at-boundary and cancel with the three-class contract, and its tests assert that a cancelled run leaves exactly the executed-and-compensable state the contract promises.

## Policy overlays

Redeploying to change policy mid-incident is too slow and too broad. An overlay is a scoped, expiring policy patch: "until 18:00, tenant acme's write tools are blocked" or "for this task class, the step budget is halved." Overlays are themselves harness events - logged, time-boxed, and reviewed in the postmortem. The overlay mechanism's own safety: overlays can tighten (block, reduce) but loosening (new grants, higher budgets) requires the normal release path - an incident tool that can also grant power is a privilege-escalation bug.

## Common mistakes

- Cancel that stops the loop but not the side effects: the run "stops" while the last tool call finishes in the background. Cancellation is a contract with each tool, or it is theater.
- Steering that requires redeployment: five-minute policy changes for five-second problems.
- The unlogged intervention: an operator blocks a tool during an incident and nobody knows - the postmortem reconstructs behavior no record explains.

## Independent exercise

Write the intervention protocol for a 2 a.m. incident: the agent is emailing customers incorrect refund amounts. Which verb, in what order, for which scope? What does the trace show the operator first? Write the overlay that stops the bleeding and its expiry. Then write the non-compensable list your harness must know before this incident, not during it.

## Retrieval questions

1. Name the six intervention verbs, from cheapest to strongest.
2. What are the three classes in the cancellation contract?
3. What can overlays tighten, and why is loosening restricted?
4. Why must cancellation be a per-tool contract?

## Mastery checkpoint

You can write an incident protocol with the right verb for each scenario, and your harness implements pause and cancel with the executed-actions report.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - runtime steering and expiring overlays
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - pause, cancel, and the contract, tested

## Previous and next

Previous: [09 Tool mediation](09-tool-mediation.md). Next: [11 Audit logging and traces](11-audit-logging-and-traces.md).
