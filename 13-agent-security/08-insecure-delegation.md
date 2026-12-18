# Insecure delegation

Module: 13-agent-security
Chapter: 08-insecure-delegation
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Secure delegation across agents: identity, scope, and expiry in the chain
- Prevent privilege laundering: your agent's authority borrowed by another
- Bound the chain of custody with revocable, purpose-bound credentials

## Prerequisites

- [07 Multi-agent and A2A](../../07-multi-agent-and-a2a/) and [12 Harness chapter 02](../../12-harness-engineering/02-agent-identity-and-least-privilege.md)

## Why this matters

Delegation multiplies reach: one agent acting for another, for a user, across a trust boundary. Each hop is a place where authority can be borrowed, amplified, or overstayed. The insecure version is embarrassingly easy to build - a shared credential, an unrestricted "do this for me" task, a peer that inherits everything the caller had. The secure version has three properties at every hop: who (identity), what (scope), until when (expiry).

## The delegation chain

```mermaid
flowchart LR
    U[User] -- "task credential:\nscope: read tenant A\nexpires 10min" --> A[Agent A]
    A -- "narrower credential:\nscope: read order 42" --> B[Agent B]
    B -- "scope check at tool" --> T[(Order store)]
    style T fill:#eee
```

The rules that make the chain safe:

1. Credentials narrow at each hop. The delegate receives less authority than the delegator holds - never equal, never more. The "just use my token" convenience is the privilege-laundering bug.
2. Purpose-bound: the task credential carries its intent (the contract), and the receiving agent's own harness checks it - delegation does not transfer purpose.
3. Expiring: the credential dies with the task. Long-lived delegation credentials are standing invitations; expiry forces the re-check that catches abuse.
4. Revocable: the delegator (or an operator) can kill the credential mid-task - and the [quarantine verb](../../12-harness-engineering/10-runtime-steering-and-cancellation.md) extends to delegated work.

## The A2A-specific checks

Over a protocol boundary, delegation security is the [card-and-server discipline](../../07-multi-agent-and-a2a/03-a2a-protocol.md): the card advertises capability, the server enforces per-caller authorization. The attack to design against: your agent delegates to a peer, and the peer - compromised or hostile - uses the delegated context to ask your agent for more ("while you are at it, also read tenant B"). The defense: the delegation's scope was fixed at issue; the peer's request for more dies at the scope check, and the request itself is a [violation event](../../12-harness-engineering/11-audit-logging-and-traces.md) in both traces.

## Common mistakes

- The shared service account across agents: everyone delegates everything to everyone, forever. One compromise is total compromise.
- Delegation without records: "agent B did it for agent A" is fine when the traces show both ends; it is an unanswerable liability when they do not.
- Scope fixed once at integration, never per task: the vendor's agent can always read all orders because the first integration needed one order.

## Independent exercise

Draw your system's delegation graph: who acts for whom, with what credential, expiring when. Mark the hops where the credential is equal-or-broader than the delegator's. Each such hop is a finding; each finding has a fix in this chapter's rules.

## Retrieval questions

1. What three properties must every delegation hop carry?
2. Why must credentials narrow at each hop?
3. What is the "while you are at it" attack, and where does it die?
4. Why does delegation need records at both ends?

## Mastery checkpoint

You can draw your delegation graph, and every hop shows who, what, and until when - with the violation path for a peer asking for more.

## References

- [07 Multi-agent and A2A](../../07-multi-agent-and-a2a/) - the protocol boundary
- [Harness identity chapter](../../12-harness-engineering/02-agent-identity-and-least-privilege.md) - the three identity levels

## Previous and next

Previous: [07 Data leakage and credentials](07-data-leakage-and-credentials.md). Next: [09 Supply-chain risk](09-supply-chain.md).
