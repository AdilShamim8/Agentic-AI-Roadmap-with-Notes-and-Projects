# Memory governance

Module: 12-harness-engineering
Chapter: 07-memory-governance
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Govern what may be written to long-term memory, not just what may be read
- Maintain a memory ledger with reasons
- Tombstone poisoned memory instead of deleting it

## Prerequisites

- [03 Agents in practice, chapter 02](../../03-agents-in-practice/02-persistence-and-memory.md) - the Store mechanics this chapter governs

## Why this matters

Memory is influence that outlives the session. A fact written today steers every future run - which means a poisoned memory entry is a persistent, self-reactivating attack. Governance is the difference between a memory system that compounds value and one that compounds errors: gated writes, a ledger of what was written and why, isolation between tenants, expiry for volatile facts, and tombstones for what must never be trusted again.

## The write gate

Reading memory is a retrieval problem; writing memory is an authorization problem. The harness gates writes:

1. Provenance check: what tier does the source of this fact hold? Tier-4 content (retrieved, external, messages) writing tier-1-style beliefs ("the user prefers we refund without asking") is the poisoning vector - a write proposal from untrusted context is quarantined or dropped.
2. Conflict rule: what happens when the new fact contradicts an existing one? The default: the newer fact wins for volatile classes (preferences), the conflict is flagged for review for stable classes (identity), and nothing silently merges.
3. Scope check: the fact is namespaced to the user or tenant whose session produced it. Cross-tenant writes are the memory equivalent of the data leak.

## The ledger

Every memory write records: the fact, the namespace, the source (which context item or tool result produced it), and the write class (observed, inferred, user-stated). The ledger answers the two questions memory systems otherwise cannot: "why does the agent believe this?" and "when did it start?" The demo harness implements the ledger as part of its trace, and its tests assert that a write from untrusted context is refused with a violation logged.

## Tombstones

When a memory entry turns out to be poisoned - injected by an attacker, or simply wrong with consequences - the response is not deletion. A tombstone marks the entry: never trust this content again, and here is why. Deletion loses the forensics and lets the same poison return through a fresh write; a tombstone is durable immunity. Expiry is the softer sibling: volatile facts carry time-to-live, and stale facts decay out of retrieval ranking rather than asserting forever.

## Common mistakes

- Write anything, remember forever: the memory pile that degrades answers slowly enough to evade endpoint metrics (the module 09 long-horizon-memory failure story).
- No ledger: "the agent believes the customer has two accounts" - since when? From what source? Unanswerable.
- Shared namespaces across tenants: the isolation bug that becomes a data breach.
- Deleting poisoned entries instead of tombstoning them.

## Independent exercise

Write the memory policy for a support agent that remembers customer preferences across sessions: which facts are volatile vs stable, the write gate rules per source tier, the expiry for each class, and the tombstone procedure. Then mark the one entry in your policy that would have prevented the "year-old preference" failure from the module 03 scenarios.

## Retrieval questions

1. Why is writing memory an authorization problem while reading it is a retrieval problem?
2. What three checks does the write gate perform?
3. What four things does a ledger entry record, and what two questions does it answer?
4. Why tombstone rather than delete?

## Mastery checkpoint

You can design the write policy, ledger, and tombstone procedure for any long-term memory system, and trace any remembered fact back to its source.

## References

- Ken Huang, Harness Engineering (researched via the official public companion repository) - the memory state-firewall and ledger patterns
- [09 Emerging topics, chapter 02](../../09-emerging-topics/02-long-horizon-memory.md) - what memory must carry, ungoverned

## Previous and next

Previous: [06 Context trust and provenance](06-context-trust-and-provenance.md). Next: [08 Execution budgets](08-execution-budgets.md).
