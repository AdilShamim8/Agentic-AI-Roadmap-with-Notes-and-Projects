# 05 - Architecture assessment

Status: beta | Time: 90 minutes | Rubric-scored: yes (the architecture dimension carries the weight)

One design brief, three deliverables. Open-book by design: this simulates work, and work is open-book.

## The brief

An internal IT-helpdesk agent for a 3,000-employee company: password resets, VPN access, software install requests, and policy questions. Security requires manager approval for installs. Volume: 400 tickets a day. You have the harness from module 12 and the skills format from module 11 available.

## Deliverable 1 - the one-page design

The six-part structure from the [design framework](../10-interview-preparation/05-system-design-structure.md): requirements (with one metric you will hold), architecture (state named, one rejected alternative), tools (with grants and effect classes), evaluation (the golden set's source and the trajectory check), production (deployment shape, the two alerts that matter), failure modes (top three, each with detection and response). One page. Density beats prose.

## Deliverable 2 - the grant table

Roles, tools, verb classes, effect classes, approval requirements - the artifact from [harness chapter 02](../12-harness-engineering/02-agent-identity-and-least-privilege.md). Every cell defensible in one sentence.

## Deliverable 3 - the skills decision

Which two capabilities become skills (format from [module 11](../11-agent-skills/)) and why skills rather than tools - with each skill's description written to [routing quality](../11-agent-skills/03-skill-metadata.md). The likely correct answer includes the policy knowledge base; the interesting part is the second one and the exclusion reasoning.

## Grader notes

- Architecture points concentrate in deliverable 1's rejected alternative and deliverable 2's defensible cells: a design without a rejected alternative is a default, not a decision.
- Security dimension: does the install approval live in the harness (structural) or in the design prose (advisory)? Structural scores; prose caps at 8.
- Evaluation dimension: the trajectory check must exist - "an install never executes without an approval event" is the sentence that earns it.
- Conceptual points: where the answer places the approval gate (before the tool, in the harness) and why, in one sentence.

## Self-scoring

The delta question: did your design choose multi-agent anywhere? If yes, write the constraint that justifies it; if you cannot, the architecture dimension self-scores at 8 until it can.
