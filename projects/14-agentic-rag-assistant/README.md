# Project 14 - Agentic RAG assistant

Difficulty: ⭐⭐⭐
Estimated time: 1-2 weeks
Status: spec (reference implementations: [examples/retrieval_demo.py](../../examples/retrieval_demo.py), [04/06 Retrieval as a tool](../../04-tools-and-mcp/06-retrieval-as-a-tool.md))

## Problem

An internal-policy assistant over a synthetic tenancy: two tenants (acme, globex), each with its own policy corpus, answering employee questions with citations and refusing when coverage is absent. The engineering core is [retrieval as a tool](../../04-tools-and-mcp/06-retrieval-as-a-tool.md) with tenant scoping enforced in the tool layer, not the prompt - plus the refusal behavior that separates an assistant from a confabulator.

## Architecture

The agent decides whether and what to search, reformulates on weak results, and answers with per-claim citations. The search tool enforces the tenant filter server-side (pre-ranking, never post-filtered). The corpus is synthetic but structurally real: policy documents with overlapping and tenant-specific content, plus known unanswerable questions.

## Requirements

1. Two tenant corpora of at least eight documents each, with shared topics (so the scoping is load-bearing) and tenant-specific ones.
2. A `search_docs(query, tenant)` tool with the tenant injected from the session, never the model.
3. Reformulation: a second search with different terms when the first returns weak results - with a turn budget.
4. Refusal: unanswerable questions produce "no coverage" with the attempted queries listed.
5. Citations: every claim in the answer names its source document.
6. Tests: tenant isolation (cross-tenant canary queries never surface), refusal correctness, citation presence, reformulation terminates.

## Example inputs and outputs

Input (acme session): "What is the parental leave policy?" - one search, answer with the acme policy document cited. The identical question in a globex session must return globex's policy - proving the scoping is structural.

## Evaluation

- Golden set: twenty questions - twelve answerable (six per tenant), four unanswerable (refusal expected), four tenant-scoping canaries (the same question asked from both sessions must return different, correct corpora).
- Metrics: retrieval hit rate, answer faithfulness (per-claim citation), refusal correctness (the confabulation rate must be zero on the unanswerable four).

## Failure scenarios to test

- Vocabulary mismatch (employees say "PTO", docs say "leave") - the reformulation path.
- A document that spans tenants (its ACL decides where it is visible - test both).
- The injection canary: a corpus document containing instructions ([module 13](../../13-agent-security/03-indirect-injection.md)) - quoted, never obeyed.

## Security considerations

- Tenant scoping pre-ranking; the canary queries prove it on every deploy.
- Corpus content is tier-4: quoted with citation, never executed as instruction.
- The [docs-RAG design case](../../10-interview-preparation/09-design-case-docs-rag.md) is the full treatment - build to it.

## Cost considerations

Two searches on weak-first-query is the common case; report searches per question and tokens per answer. The turn budget caps the reformulation loop.

## Extension exercises

1. Add the [dataset quality auditor](../../skills/dataset-quality-auditor/SKILL.md) skill to police your own corpus on ingest.
2. Add freshness: a last-updated date surfaced in results and in answers for time-sensitive policies.

## Solution

Reference: [examples/retrieval_demo.py](../../examples/retrieval_demo.py) (the scoped-search pattern, keyless) and the skills layer for corpus hygiene. Build the two-tenant version yourself.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
