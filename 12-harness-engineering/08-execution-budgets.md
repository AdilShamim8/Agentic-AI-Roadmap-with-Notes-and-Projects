# Execution budgets

Module: 12-harness-engineering
Chapter: 08-execution-budgets
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Enforce three budgets: steps, time, and tokens
- Decide the exhaustion response per budget, in advance
- Set budget values from evidence, and tune them from the trace

## Prerequisites

- [02 LangGraph core, chapter 05](../../02-langgraph-core/05-iterative-workflows.md) - the loop and its recursion cap

## Why this matters

An agent without budgets has exactly one failure mode available when something goes wrong: keep going. The loop that never converges, the tool that retries through the model, the runaway spend at 2 a.m. - all are the same absence: no enforced limit between "the run is taking longer than it should" and "the run is unbounded." Budgets are how the harness makes finiteness a property of the system rather than a hope about the model.

## The three budgets

```mermaid
flowchart LR
    S["Steps\nmax graph iterations\nexhausts: stop, report partial"]
    T["Time\nwall-clock deadline\nexhausts: stop, cancel side effects"]
    K["Tokens\ninput + output per run\nexhausts: stop, escalate"]
    R[Run] --> S & T & K
    S & T & K -- each logged per step --> L[Trace]
```

- Steps: the maximum number of iterations of the agent loop. The recursion limit is LangGraph's native version; the harness's version is per-task and checked per step, with the count in the trace. Step budgets catch logic loops.
- Time: a wall-clock deadline for the whole run. Time budgets catch what steps cannot - the single tool call that hangs for an hour, the model call that stalls. Deadlines are enforced by the harness's cancellation (chapter 10), not by the model's patience.
- Token budgets: input plus output per run. The cost control that catches quiet bloat - the tool result that grew, the context that never trims. When the budget exhausts, the run stops with a report rather than a surprise bill.

The exhaustion response is a policy decision made in advance: for research-style runs, stop and synthesize from partial state; for transactional runs, halt and surface to a human; for anything with side effects, stop and [compensate](12-checkpointing-recovery-and-compensating-actions.md). "What happens when this budget exhausts?" is a design question with a written answer, never an improvisation.

## Setting values

Budgets from vibes are either decorative (10x too high) or cruel (stop every run). The evidence path:

1. Run your golden set under tracing; read the distribution of steps, seconds, and tokens per task family.
2. Set the budget at the 95th percentile, not the mean - the mean cuts off legitimate long runs daily; the 95th catches only the tail.
3. Alert and review near-misses, not just exhaustions. A task family whose runs creep from p50 to p80 over a month is telling you something (usually tool bloat or a retry loop) before any budget trips.

## Common mistakes

- One budget to rule them all. A summarize task and a research task have wildly different honest costs; a shared step cap fails one of them systematically.
- Budgets that exhaust silently into partial results presented as complete. Exhaustion must be visible in the output ("stopped at step 6 of 8; findings incomplete").
- Time budgets without cancellation: the harness marks the deadline but nothing stops the run - a calendar, not a control.
- No trace of budget state: which step the run stopped on, what was left. The trace is what makes tuning possible.

## Independent exercise

Take the [minimal agent demo](../../examples/minimal_agent_demo.py) and add a token budget: estimate tokens per message (4 characters per token is close enough for a demo), stop at 500, and report what the run was doing when it stopped. Then deliberately craft an input that trips it, and write the exhaustion message a user should see.

## Retrieval questions

1. What does each of the three budgets catch that the others cannot?
2. Why is the exhaustion response designed in advance, and what are the three standard responses?
3. Why set budgets at the 95th percentile rather than the mean?
4. What are near-misses telling you, and why track them?

## Mastery checkpoint

You can name, for every agent you own, its three budgets, their evidence-based values, and the written exhaustion response - and point to the trace field that shows how close each run came.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - capability budgets pattern
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - all three budgets enforced, exhaustion tested

## Previous and next

Previous: [07 Memory governance](07-memory-governance.md). Next: [09 Tool mediation](09-tool-mediation.md).
