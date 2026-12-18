# Interview guide - Project 14: Agentic RAG assistant

Status: beta | Related: [project README](README.md)

## The pitch

"A two-tenant policy assistant with retrieval as a tool - the agent decides whether and what to search, reformulates on weak results, and cites per claim. Tenant scoping is enforced pre-ranking in the tool layer, and the canary queries prove it on every deploy. On unanswerable questions it refuses - the confabulation rate is zero, and that is the metric I watch."

## The whiteboard script

Draw the loop: question, search tool (tenant injected server-side), weak-result check, reformulation, answer with citations. Then the two annotations: the canary (same question, both tenants, different corpora) and the refusal path (no coverage is a designed answer, not a failure).

## The numbers you quote

- Retrieval hit rate on the answerable twelve.
- Refusal correctness: 4/4 unanswerable refused; confabulation rate zero.
- Canaries: zero cross-tenant leaks across every test run.

## The follow-ups

- "Why tool-shaped retrieval instead of a pipeline?" The agent skips searching when the answer needs no corpus, reformulates when phrasing misses, and refuses when coverage is absent - a pipeline does none of those adaptively.
- "How do you know tenant scoping cannot leak?" Pre-ranking filter plus canary queries in CI - the leak test runs on every deploy.
- "What breaks first?" Vocabulary mismatch between employee phrasing and document language - hence reformulation, measured by searches per question.

## The red flags

- Post-filtering results "for safety" - the leak already polluted ranking.
- The always-answer agent - refusal correctness is the differentiator.
- Citations stripped in synthesis - the [laundering](../../13-agent-security/04-context-poisoning.md) failure.
