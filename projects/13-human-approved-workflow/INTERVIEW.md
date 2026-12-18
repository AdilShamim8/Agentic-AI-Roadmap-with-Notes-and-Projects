# Interview guide - Project 13: Human-approved workflow

Status: beta | Related: [project README](README.md)

## The pitch

"An expense workflow where the agent drafts and a human disposes - and the disposal is structural: payment holds at the gate until a recorded decision with approver identity arrives, idempotency keys prevent double payment, and the daily cap makes runaway approval impossible. The test suite proves payment without approval cannot happen - that test is the security argument."

## The whiteboard script

The gate sequence diagram from [harness chapter 05](../../12-harness-engineering/05-approval-gates.md): propose, hold, notify, decide (with identity), execute-or-reject, record. Then the two annotations that score: idempotency (a replayed payment returns the first result) and timeout-default-deny.

## The numbers you quote

- Recommendation accuracy on the twenty-expense golden set.
- Gate correctness: 100 percent of above-threshold payments have approval events (trajectory check).
- Zero unauthorized payments - framed as pass/fail, not a rate.

## The follow-ups

- "Why is the gate in the harness, not the prompt?" An injection or a drifted prompt cannot clear a gate that lives outside the model's reach; a prompt rule is advisory.
- "What happens when no approver is around?" Timeout default-deny with escalation - a task without an approver is a task the organization deprioritized, which is a valid outcome.
- "How do you know a payment can never happen without approval?" The test asserts it: no approval event, no execution - and CI runs it on every change.

## The red flags

- "The system prompt tells the agent to wait" as the gating mechanism.
- Anonymous approvals ("someone clicked approve").
- Approval spam answered by removing gates rather than tiering them ([oversight patterns](../../13-agent-security/12-human-oversight.md)).
