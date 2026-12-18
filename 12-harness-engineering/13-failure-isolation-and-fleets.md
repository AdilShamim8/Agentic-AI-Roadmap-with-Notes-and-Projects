# Failure isolation and fleets

Module: 12-harness-engineering
Chapter: 13-failure-isolation-and-fleets
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Contain a failing agent so it cannot take others with it
- Run many agents as a fleet: queues, quotas, back-pressure
- Quarantine compromised workers instead of restarting them

## Prerequisites

- [12 Checkpointing and recovery](12-checkpointing-recovery-and-compensating-actions.md) and [08 Production](../../08-production/)

## Why this matters

One agent misbehaving is an incident. One agent misbehaving while sharing a queue, a database, and a rate limit with forty others is an outage. Isolation is the harness discipline that keeps the blast radius of any single failure bounded; fleet coordination is the same discipline at scale - many agents, shared infrastructure, one policy plane. The pattern set here (bulkheads, quotas, back-pressure, quarantine) is deliberately the same as classical distributed systems: agents inherit every old failure mode and add their own.

## The isolation bulkheads

```mermaid
flowchart TD
    subgraph T [Per tenant]
        Q1[Queue] --> W1[Worker pool]
    end
    subgraph U [Per tool class]
        Q2[Queue] --> W2[Worker pool]
    end
    M[Shared model gateway] --- Q1 & Q2
    M -- per-tenant quota --> O[Back-pressure when exceeded]
```

- Tenant bulkheads: each tenant's work queues and workers separately, so one tenant's spike is their own delay. The multi-tenancy seams of [08 Production, chapter 04](../../08-production/04-checkpointing-and-durability.md), now with queues.
- Tool-class bulkheads: destructive tools on their own execution path - a slow refund API never blocks reads.
- Shared-resource quotas: the model gateway and each upstream get per-tenant and global rate limits with back-pressure (queue, reject, or shed) chosen per class - never silent retry storms.

## The fleet's coordination needs

- Global queues with per-tenant fairness, so starvation is impossible by construction.
- Quota escalation: a legitimate large task can request more than its share, through an approval - the fleet's version of the [approval gate](05-approval-gates.md).
- Idempotent retries everywhere the fleet restarts work (the same keys as chapter 09).
- One policy plane: the registry, budgets, and traces are fleet-wide - an agent that was demoted a rung in one place is demoted everywhere, immediately.

## Quarantine, not restart

The classical response to a misbehaving worker is restart. For a possibly-compromised agent, restart is evidence destruction: the poisoned state, the trace tail, the in-flight effects - all gone. Quarantine: stop the worker, hold its outputs and memory writes pending review, capture the trace, and route its tasks elsewhere. The security module's incident procedure ([13 Agent security](../../13-agent-security/)) starts here; this chapter provides the mechanism.

## Common mistakes

- The shared everything deployment: one queue, one worker pool, one rate limit - the first misbehaving agent becomes the outage for all tenants.
- Restart-as-response for suspected compromise. The instinct is operational hygiene; the effect is forensic loss.
- Fleet policy deployed per-agent: forty copies of the registry, drifting. The policy plane is one system or it is forty opinions.

## Independent exercise

Design the bulkheads for a fleet of three agent types (research, support, coding) sharing one model gateway and one Postgres. Draw the queues, pools, and quotas; mark which resource each bulkhead protects and what its failure looks like in the metrics. Then write the quarantine procedure's first three commands.

## Retrieval questions

1. What are the three bulkhead types, and what does each protect?
2. What are the fleet's four coordination needs?
3. Why is quarantine preferred over restart for suspected compromise?
4. Why must the policy plane be fleet-wide?

## Mastery checkpoint

You can bulkhead a multi-tenant, multi-agent deployment and explain, per shared resource, what its failure mode is and which bulkhead contains it.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - fleet scalability and quarantine patterns
- [The owner's Harness-Engineering repository](https://github.com/AdilShamim8/Harness-Engineering) - advanced fleet material, separate repository
- [08 Production](../../08-production/) - the deployment substrate this coordinates

## Previous and next

Previous: [12 Checkpointing and recovery](12-checkpointing-recovery-and-compensating-actions.md). Next: [14 Data governance](14-data-governance.md).
