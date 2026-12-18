# Approval gates

Module: 12-harness-engineering
Chapter: 05-approval-gates
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Implement approval as a structural hold, not a prompt-level hope
- Record approvals with identity: who approved what, when
- Handle the gate's failure modes: timeout, denial, and the missing approver

## Prerequisites

- [03 Agents in practice, chapter 04](../../03-agents-in-practice/04-human-in-the-loop.md) and [04 Task contracts](04-task-contracts-and-intent.md)

## Why this matters

The approval gate is where [human-in-the-loop](../../03-agents-in-practice/04-human-in-the-loop.md) becomes harness engineering. LangGraph's `interrupt()` provides the pause primitive; the harness owns the policy around it: which actions gate, who must approve, what happens on timeout, and what the record says. A gate without the record is a speed bump; a gate without a timeout is a stuck task; a gate anyone can clear is not a gate.

## The gate's anatomy

```mermaid
sequenceDiagram
    participant A as Agent
    participant H as Harness gate
    participant P as Approver
    participant T as Tool
    A->>H: propose destructive call
    H->>H: hold + log pending proposal
    H->>P: notify with structured proposal
    P-->>H: approve or reject (with identity)
    H->>H: record decision + identity
    H->>T: execute only on approve
    H-->>A: resume with outcome
```

Design decisions the harness owns:

1. What gates: the destructive tool class - the rung's binding, not a case-by-case judgment. Deterministic rules ("any refund over the threshold", "any write to the production table") gate; vibes do not.
2. Who approves: a role, not a person - the on-call, the manager class. The gate resolves the role to a person at notify time, and the resolution is part of the record.
3. What the proposal looks like: structured - action, arguments, scope, amount if any, and the risk statement in one line. Approvers decide on structured proposals; they skim prose.
4. Timeout: a gate without a deadline holds the task forever. On timeout, the safe default is denial with escalation, never silent execution.

## The record

Every gate event carries: the proposal, the approver's identity, the decision, the reason if given, and the trace id of the run. This is the audit trail's most-read line - "who approved this refund" is a question with a person's name in the answer, or the system has a compliance problem. The demo harness logs all four parts and its tests assert the tool does not execute without an approval event carrying an approver identity.

## Failure modes

- Timeout: default deny, escalate. A task that cannot get its approval is a task the organization deprioritized; that is a valid outcome.
- Denial: the agent resumes with the refusal and should respond productively ("the refund was not approved; I can offer..."). The refusal is a normal input, not an error.
- The missing approver: role resolution fails; treat as timeout - never "find someone else with the same permissions".
- Approval spam: if every action gates, approvers rubber-stamp. The rung assignment from chapter 03 exists to keep gates rare enough to be taken seriously.

## Common mistakes

- The prompt-level gate: "ask the user before refunding" - the model may forget, an injection may override. The gate is in the harness or it is a suggestion.
- Unauthenticated approvals: the API that clears the gate does not verify who cleared it. The record then says "someone approved" - worthless in an audit.
- Approval without proposal detail: the approver sees "the agent wants to do something" and approves reflexively. The structured proposal is what makes approval meaningful.

## Independent exercise

Design the gate for "the agent may draft emails to customers but every send requires approval": what fields the proposal carries, who the approver role is, the timeout, and the three outcomes. Then write the one-sentence test that proves the gate exists: "the send tool does not execute unless an approval event with identity exists in the trace."

## Retrieval questions

1. What four design decisions does the harness own for gates?
2. Why is timeout-default-deny the only safe default?
3. What five things does a gate event record?
4. Why does approval spam defeat gates, and what fixes it?

## Mastery checkpoint

You can implement a gate whose record answers "who approved this, when, and on what proposal," and whose tests prove the tool cannot execute around it.

## References

- [03 Agents in practice, chapter 04](../../03-agents-in-practice/04-human-in-the-loop.md) - the interrupt/resume primitives this builds on
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - the ApprovalGate, tested end to end

## Previous and next

Previous: [04 Task contracts and intent](04-task-contracts-and-intent.md). Next: [06 Context trust and provenance](06-context-trust-and-provenance.md).
