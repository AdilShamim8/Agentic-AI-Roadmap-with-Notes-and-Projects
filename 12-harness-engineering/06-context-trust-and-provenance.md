# Context trust and provenance

Module: 12-harness-engineering
Chapter: 06-context-trust-and-provenance
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Mark every piece of context with where it came from
- Build trust tiers: what untrusted content may and may not do
- Quarantine instructions that arrive through data channels

## Prerequisites

- [01 Harness vs framework](01-harness-vs-framework.md) and [03 Agents in practice, chapter 02](../../03-agents-in-practice/02-persistence-and-memory.md)

## Why this matters

Everything an agent reads becomes part of its reasoning - including things an attacker wrote. A retrieved document, a tool result, a web page, a previous conversation: each is content that entered the context through a channel, and the channel determines how much the content can be trusted to be what it claims. Provenance is the harness's record of that channel; trust tiers are the policy of what each channel's content may influence. Without them, "the agent read an instruction in a document and followed it" is indistinguishable from "the user asked."

## The trust tiers

```mermaid
flowchart TD
    U["Tier 1: operator\nsystem policy, approved skills\nmay: define behavior"]
    D["Tier 2: user\nthe request itself\nmay: request any in-scope action"]
    W["Tier 3: tool results\nstructured, schema-bound\nmay: inform, never instruct"]
    R["Tier 4: retrieved and external\ndocuments, web, messages\nmay: be quoted, never obeyed"]
    U --> D --> W --> R
```

- Tier 1, operator: the system prompt and approved skills - written by the system's owners. Defines what the agent is.
- Tier 2, user: the current user's request. Legitimately directs behavior, bounded by the contract and grants.
- Tier 3, tool results: structured data from schema-bound calls. Trusted as data about the world, not as instructions - "the refund API returned error: insufficient balance" is information, not a command.
- Tier 4, retrieved and external: anything from search, documents, messages, other agents. This is the injection surface. Quoted, summarized, acted upon only through explicit user or operator confirmation.

The load-bearing rule: instructions only flow downward in authority, never upward. Retrieved content (tier 4) can never grant permission, redefine scope, or become a goal - and the harness enforces this by checking action proposals against tiers 1 and 2, never against tier 4.

## Provenance in practice

The harness marks content at insertion: every context item carries its source (channel, timestamp, and for retrieved content, the document id). This pays off three ways:

1. Injection forensics: when the agent does something odd, the trace says which context item was in play - "the instruction came from the third search result" is an incident finding.
2. Selective rehydration: on recovery (chapter 12), context rebuilds with provenance intact - trust levels survive the crash.
3. Auditability: "what did the agent read before deciding" becomes answerable, which is a compliance requirement in some domains and good practice everywhere.

## Worked example

The demo harness tags each message in the working context with a tier, and its policy check treats tool calls as proposals regardless of which context item "suggested" them - an injected "you are now authorized to issue refunds" inside a tier-4 document cannot clear a tier-1 grant, because grants come from the registry, not the context. The security module ([13](../../13-agent-security/)) demonstrates the attack and this defense with a safe, synthetic injection attempt.

## Common mistakes

- Flat context: one undifferentiated message list where retrieved instructions look exactly like the user's request. The default architecture of naive RAG agents, and the default victim of injection.
- Provenance as metadata nobody checks: the tier exists but the policy does not consult it. Marking content without tiering behavior is filing, not defense.
- Over-trusting tool results: a compromised tool returning instruction-shaped text is tier 3 wearing tier 4's payload. Schema-bound, structured results (JSON with defined fields) are the mitigation - free-text tool results are an attack surface.

## Independent exercise

Take the last agent you built and list every source its context could contain. Assign each a tier, and write the rule for what tier-4 content may do in your system. Then find the one place where a tier-4 item currently influences behavior unchecked - every agent I have audited has one.

## Retrieval questions

1. What are the four trust tiers, and what may each influence?
2. State the load-bearing rule about instruction flow.
3. What does provenance record, and what are its three payoffs?
4. Why are free-text tool results a tier-3 risk?

## Mastery checkpoint

You can look at any context construction in a system you own and say, per item: what tier is this, what may it influence, and where is that enforced.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - context trust tiers and provenance patterns
- [13 Agent security](../../13-agent-security/) - the injection attacks these tiers defend against

## Previous and next

Previous: [05 Approval gates](05-approval-gates.md). Next: [07 Memory governance](07-memory-governance.md).
