# Tool mediation

Module: 12-harness-engineering
Chapter: 09-tool-mediation
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Route every tool call through the harness: the registry that says no
- Mediate arguments, not just names - validation and redaction at the boundary
- Rate-limit and deduplicate the actions the registry allows

## Prerequisites

- [02 Agent identity and least privilege](02-agent-identity-and-least-privilege.md) and [04 Tools and MCP, chapter 01](../../04-tools-and-mcp/01-tool-design.md)

## Why this matters

Unmediated tool access is the raw capability gap: the agent calls your functions directly, with whatever arguments it produced, as fast as it decides. Mediation is the harness sitting in that path - every call passes identity checks, argument validation, redaction, rate limits, and the audit log. The registry from chapter 02 decides who may call; this chapter is everything else that happens between "the model emitted a tool call" and "your function runs."

## The mediation pipeline

```mermaid
flowchart TD
    P[Agent proposes: tool + args] --> V{Valid name and schema?}
    V -- no --> X1[Structured error back to the model]
    V -- yes --> G{Grant + contract + tier checks}
    G -- no --> X2[Deny + violation log]
    G -- yes --> A[Validate and redact arguments]
    A --> B{Budgets ok? Approval needed?}
    B -- exhaust/gate --> X3[Stop or hold]
    B -- yes --> R{Rate limit + idempotency}
    R -- dup --> X4[Return cached result, no re-execute]
    R -- ok --> E[Execute + audit event]
```

Each stage exists because of a specific failure it prevents:

- Schema validation: the model hallucinating an argument (the [classic trace bug](../../10-interview-preparation/11-trace-debugging-round.md)) is caught at the boundary, not deep in your function.
- Redaction: secrets and PII the harness strips before the argument is logged or the tool's upstream sees it.
- Rate limiting: the retry loop that becomes a self-inflicted denial-of-service on your own API - one call per (tool, arguments) per window.
- Idempotency keys: the same logical action twice (a replayed call after a timeout) executes once. The duplicate is returned the first result, and the log says so.

## What the model sees on refusal

A denied or invalid call returns a structured, informative result the model can adapt to - the same discipline as [tool error handling](../../01-foundations/05-structured-outputs-and-tools.md): "denied: this task may not write to orders; allowed actions: read, draft." The mediation failure mode to avoid is the silent failure - the call disappears and the model improvises around a vacuum. Refusals are data for the loop; silence is poison.

## Worked example

The demo harness's `ToolRegistry` implements the pipeline: grants checked by identity, argument validation against declared schemas, an idempotency memo per run, and a per-tool rate limit - with every decision an audit event. The tests assert each stage's failure behavior: the invalid argument is refused without the function being called; the duplicate call returns the memoized result; the un-granted call is denied and logged.

## Common mistakes

- Mediation at the tool, not in the harness: each function re-implements its own checks, inconsistently. The policy lives in one layer or it lives everywhere differently.
- Logging the arguments after redaction was forgotten - the audit log becoming the leak.
- Rate limits on the model's request rate but not the tool's action rate: the loop can make one call per turn and still send fifty emails.

## Independent exercise

Pick the three most dangerous tools in a system you know. For each, write the mediation stages: what validation, what redaction, what rate limit, what idempotency key. Then find the stage whose absence has already caused an incident you have personally witnessed - most mediation design is post-incident.

## Retrieval questions

1. What are the six stages of the mediation pipeline?
2. What specific failure does each of idempotency, rate limiting, and redaction prevent?
3. What should a refusal look like to the model, and why is silence worse?
4. Why must mediation live in one layer rather than in each tool?

## Mastery checkpoint

You can draw the mediation pipeline for any tool and name, per stage, the incident class it prevents.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - tool mediation patterns
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - the registry pipeline, stage by stage, tested

## Previous and next

Previous: [08 Execution budgets](08-execution-budgets.md). Next: [10 Runtime steering and cancellation](10-runtime-steering-and-cancellation.md).
