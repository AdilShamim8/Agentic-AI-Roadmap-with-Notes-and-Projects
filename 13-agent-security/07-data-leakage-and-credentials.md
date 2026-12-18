# Data leakage and credential protection

Module: 13-agent-security
Chapter: 07-data-leakage-and-credentials
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Enumerate the agent's leakage paths: outputs, traces, model calls, memories
- Protect credentials structurally: never in context, never in code
- Run the secrets audit as a habit, not an event

## Prerequisites

- [12 Harness chapter 14](../../12-harness-engineering/14-data-governance.md)

## Why this matters

An agent aggregates, copies, and repeats - which makes it a remarkably efficient leak. Every path where data leaves the system's control is a leakage path, and agents add several that classical applications do not have: the model call itself, the trace, the memory store, and outputs that summarize what they should not. Credentials are the special case: a secret that reaches an agent's context can be quoted, logged, remembered, and sent.

## The four leakage paths

1. Outputs: the agent's answer carries more than intended - the other tenant's order in a summary, the PII in an "example." Controlled by output validation and [classification-aware routing](../../12-harness-engineering/14-data-governance.md).
2. Traces and logs: the audit trail that redacts nothing becomes the leak with the best search interface. Controlled by redaction at write time - the [trace's second rule](../../12-harness-engineering/11-audit-logging-and-traces.md).
3. Model calls: the context sent to the provider is an egress point - controlled by data classification rules on what may enter a prompt at all, and by provider terms (training, retention, region) that are part of the data policy.
4. Memory: the store that outlives the session, accumulating what each single request would never be allowed to keep. Controlled by subject-keyed namespaces and the write gate.

## Credential protection, structurally

The rules that make credential leaks structurally impossible rather than vigilantly avoided:

1. Secrets never enter agent context. The agent never needs the password - it needs the action. The credential lives in the runtime (environment, vault), used by the tool layer; the agent's context carries the tool call, not the key.
2. Secrets never enter code or the repo. `.env` git-ignored, `.env.example` carrying names only - the repo's own [SECURITY.md](../../SECURITY.md) rules, enforced by pre-commit scanning.
3. Secrets never enter the trace. If a tool's arguments could carry one, the trace redacts at write - and the tools are designed so they cannot (the credential is injected inside the tool, not passed through it).
4. The audit: `git log -p` greps for key shapes, secret scanners in CI, and the "who can read this store" question asked of every new store, including the memory.

## The accidental aggregation leak

The quiet one: each individual access is legitimate - this support agent may read any order for the ticket in front of it - but the trace, memory, or a long conversation accumulates a view of the tenant that no request authorized. The defenses: per-request scope checks (not per-session), context trimming that discards rather than retains, and the data governance chapter's subject-keyed erasure as the pressure valve.

## Common mistakes

- "The model provider is trusted" as the whole analysis. Trust is a data policy (what classes, which regions, which training terms), not a feeling.
- Debug logging added under time pressure, capturing full contexts, left on. The incident's cause and its evidence are the same file.
- Secrets in prompts "temporarily" for the demo that became production.

## Independent exercise

Pick the last real agent conversation in your system and try to leak: could the user have asked for the other tenant's data? Would the trace show it? Where would the model call have carried it? Walk each of the four paths for one conversation - most teams find at least one path with no control at all.

## Retrieval questions

1. What are the four leakage paths unique to or amplified by agents?
2. What three places must secrets never enter?
3. What is the accidental aggregation leak, and what three defenses limit it?
4. Why is "the provider is trusted" not a data policy?

## Mastery checkpoint

You can walk any data item through the four paths and name the control at each - or the gap, which is now a ticket.

## References

- [Data governance](../../12-harness-engineering/14-data-governance.md) - classification, egress, erasure
- [SECURITY.md](../../SECURITY.md) - the repo's own safe-use rules

## Previous and next

Previous: [06 Excessive permissions](06-excessive-permissions.md). Next: [08 Insecure delegation](08-insecure-delegation.md).
