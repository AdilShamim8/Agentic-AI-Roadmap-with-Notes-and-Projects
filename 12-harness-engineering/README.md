# 12 - Harness engineering

The harness is the control plane around an agent: what it may know, decide, call, and do - enforced in code, not requested in prompts. This module teaches the harness as an engineering discipline and builds one: a runnable, tested control plane in [examples/agent_harness_demo.py](../examples/agent_harness_demo.py).

The conceptual research base for this module includes Ken Huang's Harness Engineering (Packt) - studied via the book's official public companion repository, whose ten design patterns inform the chapter arc. The treatment, code, and diagrams here are original. For the owner's advanced material, see the separate [Harness-Engineering](https://github.com/AdilShamim8/Harness-Engineering) repository.

## What you will learn

- What a harness is, and how it differs from an agent framework
- Identity and least privilege: deny-by-default tool mediation
- Graduated autonomy: approval gates and capability budgets
- Task contracts and intent validation
- Context trust boundaries and memory governance
- Execution budgets: steps, time, and tokens
- Runtime steering: cancellation, recovery, and compensating actions
- Audit logging, failure isolation, fleet coordination, and data governance

## Chapters

- [01 Harness vs framework](01-harness-vs-framework.md) - the control plane and the execution plane
- [02 Agent identity and least privilege](02-agent-identity-and-least-privilege.md) - who is asking, what may they touch
- [03 Graduated autonomy](03-graduated-autonomy.md) - autonomy as a ladder with approval gates
- [04 Task contracts and intent](04-task-contracts-and-intent.md) - declared purpose as an authorization boundary
- [05 Approval gates](05-approval-gates.md) - humans in the loop, structurally
- [06 Context trust and provenance](06-context-trust-and-provenance.md) - what the agent reads, and who wrote it
- [07 Memory governance](07-memory-governance.md) - gated writes, ledgers, and tombstones
- [08 Execution budgets](08-execution-budgets.md) - steps, time, and tokens as enforced limits
- [09 Tool mediation](09-tool-mediation.md) - the registry that says no
- [10 Runtime steering and cancellation](10-runtime-steering-and-cancellation.md) - pause, stop, recover
- [11 Audit logging and traces](11-audit-logging-and-traces.md) - the record that answers questions later
- [12 Checkpointing, recovery, compensating actions](12-checkpointing-recovery-and-compensating-actions.md) - what rolls back and what cannot
- [13 Failure isolation and fleets](13-failure-isolation-and-fleets.md) - containing damage, coordinating many
- [14 Data governance](14-data-governance.md) - classification-aware routing and egress

## The runnable layer

- [examples/agent_harness_demo.py](../examples/agent_harness_demo.py) - an original educational harness: deny-by-default tool registry, per-task identity, capability allowlists, step/time/token budgets, approval gates, structured execution traces, cancellation, checkpoint recovery, and policy-violation handling - all keyless and deterministic
- Tests in [examples/tests/test_agent_harness.py](../examples/tests/test_agent_harness.py) - every guarantee above is asserted

## Prerequisites

- [03 Agents in practice](../03-agents-in-practice/) (HITL, tools, state) and [08 Production](../08-production/)
- [11 Agent Skills](../11-agent-skills/) - skills propose; the harness disposes

## Time

1 to 2 weeks at 2 to 3 hours per day - read a chapter, then find the same control in the demo harness's code and tests.

## What is next

[13 Agent security](../13-agent-security/), where these controls meet adversarial thinking: the harness is the defense, and this module is where you learned to build it.
