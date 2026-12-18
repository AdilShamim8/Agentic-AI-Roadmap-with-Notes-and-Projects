# Output validation

Module: 13-agent-security
Chapter: 11-output-validation
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Validate what leaves the agent: to users, to downstream systems, to the world
- Enforce shape, scope, and content rules at the boundary
- Build the validation layer that turns LLM output into trustworthy input

## Prerequisites

- [01 Foundations, chapter 05](../../01-foundations/05-structured-outputs-and-tools.md)

## Why this matters

Everything so far defends what happens inside. Output validation defends what happens next: the user who acts on the answer, the downstream system that parses the report, the email that goes to a customer. Agent output is trusted in proportion to how useful the agent is - which means an agent that is 95 percent right gets 100 percent of the trust, and the 5 percent lands wherever it wants. Validation is the boundary where the 5 percent gets caught.

## The three validation dimensions

1. Shape: the output conforms to the schema the receiver expects. Structured outputs at generation (the [foundations](../../01-foundations/05-structured-outputs-and-tools.md) chapter) get you most of the way; validation at the boundary catches what generation let slip and what post-processing mangled. The [structured report validator skill](../../skills/structured-report-validator/SKILL.md) is this dimension, working.
2. Scope: the output contains only what this run may contain - the caller's tenant, the requested entity, no other customer's data riding along in a "helpful" summary. Scope validation compares the output's references against the contract's scope, the same comparison the [mediation pipeline](../../12-harness-engineering/09-tool-mediation.md) makes for tool calls.
3. Content: the rules that are policy, not shape - PII in a channel that forbids it, links to domains not on the allowlist, dollar amounts outside the approved band, claims of certainty the system has not earned. Where shape and scope are mechanical, content rules are a rule set applied at the boundary, and their violations are logged, not auto-corrected (a validator that silently rewrites the output is a new untrusted component).

## Where the boundary sits

Validation happens at the last point the system controls: before the message renders to the user, before the report is written to the downstream store, before the email sends. It is the final [mediation stage](../../12-harness-engineering/09-tool-mediation.md) - the same pipeline, applied to the agent's own product rather than its tool calls. A violation there has the same three responses as any mediation denial: fix (retry with the violation fed back), hold (human review), or block.

## Common mistakes

- Trusting the prompt: "always respond in the JSON schema" is advice; a validator that rejects non-conforming output is a contract. The downstream parser is the entity that suffers when this distinction is skipped.
- Validating shape but not scope: perfectly formatted output carrying the wrong tenant's data passes every schema check. Scope needs its own comparison.
- The silent autocorrect: validators that rewrite rather than reject accumulate a second, unlogged behavior - and the user sees output the agent never produced.

## Independent exercise

Write the validation rule set for one real output of your agent: the shape (schema), the scope (what references may appear), and three content rules (what must never appear). Then run the last ten real outputs against it. The violation you find is either a rule you were missing or a bug you just caught - both worth the twenty minutes.

## Retrieval questions

1. What are the three validation dimensions, and what does each catch?
2. Where does the boundary sit, and why there?
3. What are the three responses to a validation violation?
4. Why is silent autocorrect an anti-pattern?

## Mastery checkpoint

Every consumer of your agent's output - user, system, third party - has a named validator with shape, scope, and content rules, and you know its recent violation log.

## References

- [Tool mediation](../../12-harness-engineering/09-tool-mediation.md) - the same pipeline, applied to outputs
- [skills/structured-report-validator](../../skills/structured-report-validator/SKILL.md) - the shape dimension as a working skill

## Previous and next

Previous: [10 Sandbox boundaries](10-sandbox-boundaries.md). Next: [12 Human oversight as a control](12-human-oversight.md).
