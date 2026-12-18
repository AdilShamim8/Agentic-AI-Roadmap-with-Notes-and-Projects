# Report template

The fixed skeleton the generator fills. Every section appears in the output, in this order. Replace the bracketed guidance; keep the headings.

---

# [Title: what this document covers, in plain words]

Audience: [engineers | managers | end users]

## Summary

[At most 150 words. The decision-maker's view: what this is, why it matters, and the single most important takeaway. No implementation detail survives here.]

## Findings

[The practitioner's view, and the longest section. Numbered findings, each one: what it is, the evidence, and the consequence. Code or commands in fenced blocks. This is where the work lives.]

## Recommendations

[At most five numbered items, each a sentence with an owner-shaped verb. Each item must be actionable by the document's reader without further research. If a finding has no recommendation, say why in one clause.]

---

## Section rules (for the generator)

- A section with no content gets exactly: "Not applicable: [reason]" - never delete the heading, never leave brackets.
- The title contains no colons or version numbers; versions go in the document's first line of content.
- If the material changes during writing, restart the Summary section; a stale summary is the most expensive defect in this template.
