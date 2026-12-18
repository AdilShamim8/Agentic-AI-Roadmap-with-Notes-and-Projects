# 02 - The mastery rubric

Status: beta | Applies to: every scored assessment

The 100-point rubric. Two structural rules before the points: a critical security failure or a critical correctness failure caps the total at 49 regardless of other scores - the assessment is failed until the failure is fixed and the assessment retaken.

## The five dimensions

### Conceptual understanding - 25 points

- 21-25: Explains mechanisms at the level a chapter teaches them, in their own words, and correctly places the concept in the system (what layer, what failure it exists to prevent). Can teach it.
- 13-20: Correct on mechanism, shaky on placement - knows what a checkpointer does, less sure when it matters. The interviews-ready line is 20; below it, reread the module's first chapter.
- 0-12: Vocabulary without mechanism. Remediate with the module's quiz and the question bank, then retry.

### Implementation correctness - 30 points

- 25-30: The code runs from a clean checkout; edge cases named in the assessment are handled; types and errors are deliberate; the tests in the submission cover the load-bearing paths.
- 16-24: Runs on the happy path; one or two named edge cases missed or mishandled; tests exist but test the demo, not the edges.
- 0-15: Does not run, or runs only after grader fixes. 30 points is the largest block for a reason: implementation carries the most weight.

### Architecture decisions - 15 points

- 12-15: Chose a pattern/grant structure/deployment shape the assessment's constraints justify, named one rejected alternative, and said why. The "why" is the whole dimension.
- 8-11: Reasonable choice, unjustified or justified by preference rather than constraint.
- 0-7: Default choice, or a choice that fights the stated constraints (multi-agent for a single-domain task, prompt-level safety where a gate was asked for).

### Evaluation and debugging - 15 points

- 12-15: Built or reused a measurement matching the risk (a trajectory check where the failure is behavioral, exact-match where the output is discrete); diagnosed the planted bug in the debugging assessment from the trace, not from re-reading all the code.
- 8-11: Measured something adjacent; debugging found the bug but by archaeology.
- 0-7: Shipped unmeasured; debugging was print-statement roulette.

### Security and reliability - 15 points

- 12-15: The destructive path is gated structurally; untrusted input is treated as data; failure paths end somewhere deliberate; secrets nowhere in code or context.
- 8-11: Some controls present by instinct, not by policy; one path trusts input it should not.
- 0-7: Prompt-level safety in a context that asked for structure. This is the dimension most likely to trigger the cap.

## Using the rubric

Score yourself first, with the points, per dimension, written down. Then read the grader notes and rescore. The two-line delta is the assessment's second output: it calibrates your self-assessment, which is the professional skill of knowing what you do not know.

## Thresholds

- 80+, no cap triggered: mastery. Move on.
- 65-79: competent with a specific gap - the lowest dimension names the remediation path ([08](08-remediation.md)).
- Below 65 or capped: not yet. The cap means fix the specific failure first; the points mean reread with a purpose.

## What the rubric does not score

Speed (untimed by design), cleverness, and quantity. A submission that does less, correctly and measured, outscores one that does more, unreliably. That is the value system of the whole curriculum, in one rubric.
