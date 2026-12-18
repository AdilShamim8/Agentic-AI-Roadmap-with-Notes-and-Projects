# 03 - Agent Skills

## Bibliography

- Author: Lucas Soares
- Publisher: O'Reilly Media, 2026 (ISBN 979-8-3416-7397-7 per the publisher's listings)
- Official page: https://www.oreilly.com/library/view/agent-skills/0642572327590/

## Verified source access

Public publisher description only. The publisher's listing describes the book's scope (what Agent Skills are, where they sit, how to design and implement them, task structuring, and the "primitives" skills enable); no public table of contents was available at research time. This guide analyzes that verified public scope - nothing beyond it is attributed to the book.

## Intended audience

Per the public description: developers and practitioners building agents who want task-specific expertise to be a designed, reusable artifact - for personal and business automation.

## Why the book is useful

It is the book-length treatment of the idea [module 11](../11-agent-skills/) teaches: expertise as a package - designed, versioned, discovered, and loaded on demand - rather than pasted into prompts. A book on this arrives at exactly the moment the open Agent Skills specification made the format portable, which is the version this curriculum implements.

## Original engineering takeaways (ours)

1. Skills are the answer to a routing problem, not a format problem: the interesting design question is always "when should this knowledge load," which is a selection question before it is a packaging one ([chapter 08](../11-agent-skills/08-skill-selection.md)).
2. Task structuring - the description's second theme - is where most of the value hides: a skill that restructures a vague request into a checkable procedure outperforms a skill that merely adds knowledge to context ([chapter 04](../11-agent-skills/04-writing-skill-instructions.md)).
3. The "primitives" framing (from the public description) is the strategic claim worth testing: if skills compose, they are infrastructure; if they do not, they are prompt libraries with folders. Our treatment bets on composition with [bounds](../11-agent-skills/10-skill-composition.md).

## Relevant repository lessons

- [Module 11 - Agent Skills](../11-agent-skills/) - the full curriculum: format, runtime, evaluation, security
- [skills/](../skills/) - five working skills in the spec layout
- [The skill runtime](../examples/skill_runtime_demo.py) - discovery, selection, activation, guarded execution

## Practice suggestions

Before reading: use the skill runtime and write one skill of your own. While reading: mark every claim about when to load - selection is the discipline the book can deepen most. After: rewrite your skill's description and instructions against [chapter 03 and 04](../11-agent-skills/03-skill-metadata.md) of our module, and diff the activation behavior.

## Further reading

- [The Agent Skills specification](https://agentskills.io/specification.md) - the open format, primary source
- [Harness engineering, chapter on context trust](../12-harness-engineering/06-context-trust-and-provenance.md) - where loaded expertise sits in the trust model

## Attribution

Soares, L. (2026). Agent Skills. O'Reilly Media. This guide's analysis is original, based on public publisher descriptions; the book's text was not accessed.
