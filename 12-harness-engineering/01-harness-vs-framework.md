# Harness vs framework

Module: 12-harness-engineering
Chapter: 01-harness-vs-framework
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Define the harness: the control plane around an agent
- Separate control plane from execution plane cleanly
- Explain why the harness, not the prompt, is where safety lives

## Prerequisites

- [01 Foundations](../../01-foundations/) and [02 LangGraph core](../../02-langgraph-core/)

## Why this matters

Frameworks answer "how does the agent run?" Harnesses answer "what is the agent allowed to do while running?" The distinction is the difference between a demo and a system. An agent framework - LangGraph included - provides the execution loop; the harness is the layer that mediates every tool call, enforces budgets, pauses for humans, records what happened, and can stop the run. Teams that skip the harness put their safety policy in prompts, and prompts are advisory.

## The two planes

```mermaid
flowchart TD
    subgraph CP [Control plane - the harness]
        I[Identity and policy]
        B[Budgets: steps, time, tokens]
        A[Approval gates]
        T[Trace and audit log]
        R[Recovery and steering]
    end
    subgraph EP [Execution plane - the framework]
        M[Model call]
        G[Graph nodes and edges]
        W[Tool execution]
        S[State and checkpoints]
    end
    I -- allow or deny --> W
    B -- exhaust: stop --> M
    A -- pause until approved --> W
    R -- cancel or resume --> G
    W -- every call logged --> T
```

The execution plane is where the agent thinks and acts; the control plane is where the system decides what may happen. The harness does not replace the framework - it surrounds it. In LangGraph terms: your graph runs inside a harness that owns the tool registry, the budget checks, the interrupt policy, and the trace.

## The boundary rule

The harness's defining property: expertise proposes, the control plane disposes. When the agent decides to call a tool, the decision is a proposal; the harness checks identity, capability, budget, and approval before anything executes. This is the same rule as [skill security](../../11-agent-skills/15-skill-security.md), generalized: any instruction - from a user, a prompt, a skill, or retrieved content - is advisory until the harness's policy makes it behavior.

Three consequences follow:

1. Safety is testable. A policy is code; a prompt is hope. The harness in this module's demo has tests asserting that unauthorized calls are refused - the test suite is the safety argument.
2. Safety survives model changes. When the provider deprecates a model tier and behavior shifts, the harness's deny-by-default posture is unchanged - the prompts may drift, the policy cannot.
3. Incidents are answerable. Every decision the harness makes is a log line: what was proposed, what was allowed, denied, or escalated, and why.

## The comparison, at a glance

| Question | Framework (execution) | Harness (control) |
|---|---|---|
| What runs when? | Graph edges, nodes | Policy: who, what, how much |
| Who decides a tool call? | The agent proposes | The harness disposes |
| Where are limits? | Recursion limit (one kind) | Steps, time, tokens, scope, rate |
| Where is the human? | interrupt() primitive | Approval workflow with records |
| What is remembered? | State and checkpoints | Audit trail of decisions |

## Common mistakes

- Harness as prompt: "the system prompt says never call the refund tool" - advisory, unenforceable, and the first thing an injected instruction attacks.
- Control plane inside the nodes: policy checks scattered through graph code become inconsistent. The harness is a layer, not a style.
- The invisible harness: policies nobody can list. If you cannot enumerate what your agent is allowed to do, you do not have a harness - you have luck.

## Independent exercise

Take any agent you have built and write its implicit policy: every tool, who may call it, with what limits, and what requires a human. Most agents have never had this written down. Then mark which lines your current system actually enforces in code - that gap is your harness backlog.

## Retrieval questions

1. What question does a framework answer, and what question does a harness answer?
2. State the boundary rule, and name its three consequences.
3. Why does prompt-level safety fail model changes while policy-level safety does not?
4. What makes a harness's safety testable?

## Mastery checkpoint

You can draw the two planes for any agent system, place every control you know on the correct plane, and name what lives in the gap when a system has no harness.

## References

- Ken Huang, Harness Engineering (Packt) - researched via the official public companion repository; the control-plane framing informs this chapter
- [The owner's Harness-Engineering repository](https://github.com/AdilShamim8/Harness-Engineering) - advanced material, separate repository
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - the two planes, running

## Previous and next

Previous: [11 Agent skills](../../11-agent-skills/). Next: [02 Agent identity and least privilege](02-agent-identity-and-least-privilege.md).
