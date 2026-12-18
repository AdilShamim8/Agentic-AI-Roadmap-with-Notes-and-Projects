# Style rules

Loaded when drafting hits an ambiguous case. The SKILL.md carries the procedure; this file carries the judgment calls.

## Voice and person

- Active voice, present tense for what the system does, past tense only for what happened during the work.
- "The agent routes support requests" - not "support requests are routed by the agent", not "the agent will route".
- First person plural for team decisions ("we chose X because Y"); never first person singular - the document outlives its author.

## Audience rules

- Engineers: mechanisms and failure modes are the content. An engineer reading Findings must be able to reproduce the work.
- Managers: the Summary carries 80 percent of the value. Cost, risk, dates, and the decision needed from them appear in the first 50 words.
- End users: task language, not system language. "Your report arrives Friday", not "the async pipeline emits the artifact".

## Specificity rules

1. Every claim of quantity has a number with its source: "12 rows failed validation (see the audit output in Findings 2)".
2. Every "several", "some", or "various" is a defect. Replace with the count or drop the sentence.
3. Comparisons name their baseline: "faster" is not a finding; "faster than the 2.1s baseline" is.
4. Unknowns are stated as unknown: "latency under load is unmeasured" - never guessed in either direction.

## Length discipline

- Summary: 150 words maximum. If it does not fit, the finding list is unbalanced - fix the findings, not the summary.
- Findings: no single finding longer than ten lines; split compound findings into two.
- Recommendations: five items maximum. A sixth item means the document is trying to be two documents; note the second document as a recommendation.

## The two defects worse than any style choice

1. The invented detail: any sentence the material does not support. Documentation that fabricates is a liability document.
2. The stale summary: written first, never revisited after the findings changed. Always the last section drafted or revised.

## Edge cases

- Material contradicts itself: document the contradiction as a finding, do not silently pick a side.
- The work failed: findings describe what was attempted and where it stopped; recommendations cover the retry. A failed-work document is a valid document.
- The user asks for tone changes ("make it punchier"): apply to Summary and Recommendations only; Findings stay sober.
