# Data governance

Module: 12-harness-engineering
Chapter: 14-data-governance
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Classify data, and route tool access by classification
- Enforce egress and residency at the mediation boundary
- Prove erasure across memory and traces

## Prerequisites

- [09 Tool mediation](09-tool-mediation.md) and [07 Memory governance](07-memory-governance.md)

## Why this matters

The harness's earlier controls answer "who may act." Data governance answers "what may flow" - which classifications of data may reach which tools, which regions it may transit, and what must be provably deletable. An agent reads more than a human operator ever did, and writes its reads into contexts, memories, logs, and model calls; without governance, the agent becomes the data leak with the best uptime.

## Classification-aware routing

Every data source carries a classification (public, internal, confidential, restricted - or your org's equivalent), and the mediation boundary checks it like any other grant:

```mermaid
flowchart LR
    A[Tool proposed with data] --> C{Classification of data?}
    C -- restricted --> G1{Tool approved for restricted?}
    C -- confidential --> G2{Tool approved for confidential?}
    G1 -- no --> D[Deny + log]
    G2 -- no --> D
    G1 -- yes --> E[Redact + execute]
    G2 -- yes --> E
    C -- internal or public --> E2[Execute + log]
```

The failure to design against: classification as documentation - labels in a spreadsheet, checked by nobody. The label must ride with the data (from the store, the tool result, the document metadata) and the registry must consult it, the same lookup as the identity grant.

## Egress and residency

- Egress: which destinations may receive which classifications. A restricted record may be read into a context and summarized, but never pasted into an outbound email; the model gateway itself is an egress point - restricted data may require an in-region, no-training endpoint, enforced at the client, not the prompt.
- Residency: where state, checkpoints, memory, and traces live, matching the tenant's region. The checkpointer namespaces and the memory namespaces from earlier chapters carry the region with them.

## Provable erasure

The right to be forgotten meets the systems that remember everything. An erasure request must cover: the checkpoints and memory entries for that subject, the trace records that quote them, and any derived artifacts. The design that makes this provable:

1. Subject-keyed namespaces everywhere (memory, checkpoints, traces indexed by subject).
2. Tombstones rather than deletion where forensics require retention (chapter 07) - the legal team defines the balance; the harness implements one mechanism.
3. An erasure report: what was erased or tombstoned, where, and when - the compliance artifact.

## Common mistakes

- Governance as a prompt: "do not include PII in responses" - unenforceable at exactly the moment it matters.
- The ungoverned model call: egress controls on tools but the model gateway sends everything everywhere, with training terms unexamined.
- Traces that keep secrets: the audit log exempted from erasure because nobody designed it in scope. Redaction at write time (chapter 11) is what keeps the log governable.

## Independent exercise

Write the data policy for a support agent serving EU customers: the four classifications in your system, which tools each may reach, where checkpoints and traces live, and what an erasure request touches. Then find the flow your current design leaks through - most teams find it is either the trace, the model gateway, or the memory ledger.

## Retrieval questions

1. What does classification-aware routing check, and where?
2. Why is the model gateway an egress point?
3. What three things must a subject-keyed namespace design cover for erasure?
4. Why does redaction-at-write make traces governable?

## Mastery checkpoint

You can write the classification-to-tool routing table for an agent, the residency map, and the erasure procedure with its report - and name the flow your own system currently leaks through.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - classification-aware routing and governance patterns
- [08 Production, chapter 06](../../08-production/06-governance-and-safety.md) - the governance baseline this extends

## Previous and next

Previous: [13 Failure isolation and fleets](13-failure-isolation-and-fleets.md). This is the final chapter of module 12 - next is [13 Agent security](../../13-agent-security/), where the harness meets adversarial thinking.
