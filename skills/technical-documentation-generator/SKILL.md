---
name: technical-documentation-generator
description: Generates technical documentation from code or specs by filling a fixed report template with an audience-appropriate summary, findings, and recommendations. Use when the user asks to document, write up, or summarize technical work into a report or README. Does not validate existing reports - use structured-report-validator for that.
license: MIT
compatibility: No runtime requirements; plain text generation. Optional Python 3.10+ only if the user supplies code to inspect.
metadata:
  author: agentic-ai-roadmap
  version: "1.0.0"
---

# Technical documentation generator

Produce a technical document by filling the fixed template in [assets/report-template.md](assets/report-template.md). The template is the contract: every section appears, in order, filled with content that matches its stated audience.

## Steps

1. Establish the inputs and the audience. Required: the material to document (code, spec, notes, a session of work) and the audience (engineers, managers, end users). If the audience is unstated, ask once; if the material is missing, say so and stop.
2. Read the template at assets/report-template.md. Every section of the template must appear in the output; do not rename or reorder sections.
3. Draft each section against its audience rule from [references/style-rules.md](references/style-rules.md): the summary for decision-makers, the findings for practitioners, the recommendations for the next actor.
4. Fill every placeholder. A section with no content gets the template's stated no-content line ("Not applicable: <reason>"), never a placeholder left standing.
5. Check lengths against the style rules: summary at most 150 words; findings as the longest section; recommendations as a numbered list of at most five items.
6. Return the completed document as Markdown. State the audience you wrote for in one line under the title.

## Example

Input: "document this function: sorts tickets by priority then age" for engineers
Output shape: title line, audience line, Summary ("Sorts open tickets by priority, breaking ties by age..."), Findings (the algorithm, edge cases, complexity), Recommendations (extract to a utility, add a stability note to the docstring).

## Edge cases

- Material too thin to document: say what is missing and stop - a document that invents detail is worse than none.
- Multiple audiences requested: write for the more technical one and note the second audience as future work in Recommendations.
- The user wants a different template: fill this template first, then note the divergence; do not silently substitute their template for this skill's contract.

## Scope

Writes documentation only. Does not modify code, does not run it, and does not validate the resulting report - that is the structured-report-validator's job.
