# Project 11 - Framework-free agent

Difficulty: ⭐⭐
Estimated time: 3-5 days
Status: spec (reference implementation: [`examples/minimal_agent_demo.py`](../../examples/minimal_agent_demo.py))

## Problem

Build a working agent with no orchestration framework: a while loop, tools as plain functions with schemas, history as a list, and a step budget. Then extend it with the two things a framework would otherwise hand you: tool-result validation and a scripted trace. The point is to own every part of the loop you will later let LangGraph name for you.

This is the prerequisite project for the entire curriculum - if you have built this, every later concept lands on familiar ground.

## Architecture

The loop from [foundations chapter 06](../../01-foundations/06-minimal-agent-without-a-framework.md): model call, tool-call check, execution, observation append, budget check. Your extension adds a validation layer between tool and history and a per-step trace record.

## Requirements

1. At least four tools over a synthetic domain (contacts, orders, or your own).
2. Typed schemas and docstrings for every tool.
3. A step budget with a designed exhaustion behavior.
4. Structured tool errors routed to the model as text.
5. A printed trace: one line per step (proposal, result, budget state).
6. A test file covering: termination, budget exhaustion, unknown tool, unknown argument, error routing.

## Setup

Reference implementation: `python examples/minimal_agent_demo.py` - runs keyless with the scripted decision layer. Build your own in a new file; treat the reference as the shape to reach, not the code to copy.

## Example inputs and outputs

Input: "Where is order 42 and can it be refunded?" - the loop calls `get_order_status`, then `refund_policy`, then answers with both facts. Your trace shows two tool calls, the budget decreasing, and a final answer.

## Evaluation

- Golden set: eight requests (four answerable, two needing two tools in sequence, two unanswerable). Expected: correct final answer, correct tool sequence, correct refusal on the unanswerable.
- Metrics: task success rate; steps per task (should be tight); budget-exhaustion rate (zero on the golden set).
- Extension exercise: measure tokens per task with a 4-chars-per-token estimate and add a token budget.

## Failure scenarios to test

- A request that needs a tool that does not exist (the schema-less path).
- A tool that errors on every call (the loop must not retry forever - the budget proves it).
- An ambiguous request (two tools both plausible - your routing answer is allowed to ask).

## Security considerations

- Tools return structured errors, never stack traces (the model routes on the text).
- The budget is the only thing standing between a confused model and an infinite billing loop - state that in your README.
- No secrets in the synthetic domain; nothing to leak by design.

## Cost considerations

Keyless by design. With a live model: every turn resends history; report tokens per task from your trace and note the linear growth.

## Extension exercises

1. Add a second decision layer (a "router" that picks a tool subset per request) and measure wrong-tool rate against the full-set baseline.
2. Replace the scripted model with a real one behind the same interface - the loop must not change.

## Solution

Reference: [examples/minimal_agent_demo.py](../../examples/minimal_agent_demo.py) with tests in [examples/tests/test_minimal_agent.py](../../examples/tests/test_minimal_agent.py). Build yours first; compare the budget and error-routing handling after.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
