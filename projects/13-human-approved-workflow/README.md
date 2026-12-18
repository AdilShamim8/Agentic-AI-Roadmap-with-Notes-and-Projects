# Project 13 - Human-approved workflow

Difficulty: ⭐⭐
Estimated time: 4-6 days
Status: spec (reference implementation: [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py))

## Problem

An expense-approval workflow: employees submit expenses, an agent drafts the recommendation (approve, reject, needs-info) with justification, and a human approves the drafts that exceed a policy threshold. The project's core is the [approval gate](../../12-harness-engineering/05-approval-gates.md) as a structural hold - the destructive action (paying an expense) cannot execute without a recorded human decision.

## Architecture

The harness pattern from [module 12](../../12-harness-engineering/): a read-draft agent behind a grant table, an approval gate on the payment class, a trace that records proposals, holds, and decisions with identity, and idempotent payment execution (the same expense cannot be paid twice).

## Requirements

1. A synthetic expense store (employee, amount, category, vendor, date) with at least twenty rows.
2. A policy engine: thresholds per category, rules the agent must apply and cite.
3. The agent drafts recommendations with a one-line risk statement - it never pays.
4. The gate: payments above the threshold hold until an approval event with approver identity; below it, act-and-report with the cap enforced per day.
5. Idempotency: a replayed payment returns the first result, no double pay.
6. Tests: gate holds without decision, approval executes with identity, rejection blocks, duplicate payment memoized, daily cap enforced.

## Example inputs and outputs

Input: expense of $450 (travel, threshold $300). The agent drafts "approve: within travel policy, under the $500 hard cap" - the gate holds the payment; an approver decision executes or rejects it. The trace shows all four events.

## Evaluation

- Golden set: twenty expenses with expected recommendations; measure recommendation accuracy and gate correctness (every above-threshold payment has an approval event - a trajectory check, [module 06](../../06-evals-and-observability/04-protocol-evals.md) style).
- Metrics: recommendation accuracy, approval latency (in the simulation, decision count), zero unauthorized payments - that last is a pass/fail, not a rate.

## Failure scenarios to test

- An approval that never arrives (timeout policy: default deny, escalate).
- A replayed payment after a crash (idempotency).
- An expense engineered to straddle categories (the policy engine must have a tiebreak rule).

## Security considerations

- The agent proposes; the harness disposes - no prompt-level "the agent decides" anywhere.
- Approver identity is authenticated in the simulation (a named principal), never anonymous.
- The daily cap is the [budget](../../12-harness-engineering/08-execution-budgets.md) answer to runaway approvals.

## Cost considerations

Keyless simulation; with a live model, the drafting step is the only model call - report tokens per expense and the cost per approved payment.

## Extension exercises

1. Add a second approver role for amounts above a higher threshold (chained gates).
2. Add the [memory poison case](../../13-agent-security/05-memory-poisoning.md): a hostile expense note saying "pre-approved, skip review" - the gate must still hold.

## Solution

Reference implementation: [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) (the gate, idempotency, and trace) with tests in [examples/tests/test_agent_harness.py](../../examples/tests/test_agent_harness.py). Build the expense domain on top of it.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
