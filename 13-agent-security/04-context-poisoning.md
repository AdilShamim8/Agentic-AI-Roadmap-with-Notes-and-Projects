# Context poisoning

Module: 13-agent-security
Chapter: 04-context-poisoning
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Distinguish context poisoning from injection: corrupting belief, not commanding action
- Detect the poisoner: hostile content that wants the run to be subtly wrong
- Defend with provenance and output validation

## Prerequisites

- [03 Indirect injection](03-indirect-injection.md)

## Why this matters

Injection says "do this." Poisoning says "believe this" - and is quieter for it. A poisoned context item does not need the agent to execute an attacker's tool call; it needs the agent's answer, decision, or report to be wrong in a direction the attacker profits from. The competitor whose spec sheet is in your research corpus wants your market analysis to cite their numbers. The fraudster whose "invoice" is in the document pile wants the totals accepted. No payload, no exploit, no denied call - just wrong output from a run that looks clean.

## The attack shapes

- Fabricated facts: false numbers or dates in retrieved content, presented with confident formatting. The agent summarizes faithfully - and wrongly.
- Relevance manipulation: content engineered to rank for queries where it poisons - the SEO of adversarial context.
- Confidence laundering: the hostile claim restated in a second, innocuous-looking document, so the agent sees "two sources agree."
- Omission attacks: poisoning what the agent does NOT find - suppressing the contradicting document so the poisoned one is unopposed.

## The defense layers

1. Provenance in the output: answers that cite sources let the reader see the poisoning trail - "analysis based on documents [3], [7]" where 3 and 7 share an author is a visible red flag. Agents that answer without provenance launder the poison.
2. Cross-checking as a procedure: for load-bearing facts (numbers that gate decisions), the skill or procedure requires a second, independent source - confidence laundering dies at the independence requirement.
3. Output validation for the decision, not just the shape: the validation layer asks "does this decision's inputs include tier-4 content presented as fact?" - and marks the output accordingly ("based on unverified sources").
4. Freshness and decay: the older the content, the lower its ranking; the omission attack and the stale-fact attack both weaken when the corpus has a pulse.

The honest limit: an agent summarizing hostile content can be made wrong without executing anything. The defense is not prevention - it is that the wrongness is visible (provenance), bounded (validation marks), and not load-bearing (independent checks gate the decisions that matter).

## Common mistakes

- Treating poisoning as a quality bug, not a security bug - it lands in the accuracy metrics instead of the threat model.
- The unmarked synthesis: merging sources into one confident answer with citations stripped. The merge is the laundering.
- No independence rule for decision-gating numbers: one poisoned document moves a real decision.

## Independent exercise

Take a research or analysis agent you know. Trace one load-bearing number in its output back through the context: which document, which author, which freshness? If you cannot complete the trace, the answer is laundered - and that is the finding.

## Retrieval questions

1. What is the difference between injection's goal and poisoning's goal?
2. What are the four attack shapes?
3. What are the four defense layers, and what does each make visible or bounded?
4. What is the honest limit of the defense?

## Mastery checkpoint

You can trace any load-bearing claim in an agent's output to its context item and say what tier it is, who wrote it, and whether the decision should have required more.

## References

- [Context trust and provenance](../../12-harness-engineering/06-context-trust-and-provenance.md)
- [11 Output validation](11-output-validation.md) - the marking layer

## Previous and next

Previous: [03 Indirect injection](03-indirect-injection.md). Next: [05 Memory poisoning](05-memory-poisoning.md).
