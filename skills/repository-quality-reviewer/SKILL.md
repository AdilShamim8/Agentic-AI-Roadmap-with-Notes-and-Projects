---
name: repository-quality-reviewer
description: Reviews a repository for documentation hygiene, structure, and consistency against a defined rubric, producing a prioritized findings list. Use when the user asks to review, audit, or assess a repository, codebase, or docs for quality or maintainability. Does not run tests or fix anything - reports only.
license: MIT
compatibility: No runtime requirements; reads files in the target repository only.
metadata:
  author: agentic-ai-roadmap
  version: "1.0.0"
---

# Repository quality reviewer

Review a repository against the rubric in [references/review-rubric.md](references/review-rubric.md) and return a prioritized findings list. Read-only: this skill reports; it never modifies, formats, or fixes.

## Steps

1. Establish scope: which repository or directory, and whether the review covers documentation only, structure only, or both. Default: both.
2. Walk the repository at the top level first: README presence and first screen, LICENSE, CONTRIBUTING, a coherent directory naming scheme.
3. Sample the content: read two files from each top-level directory - the entry file and one other chosen at random. Rate each against the rubric's five categories.
4. Check cross-referencing: from the sampled files, follow three internal links. A dead internal link is a blocker-severity finding, not a note.
5. Score each rubric category pass/warn/fail with one line of evidence per rating.
6. Return findings ordered by the rubric's priority: correctness (dead links, claims contradicted by the files) first, then orientation (can a newcomer start?), then hygiene (naming, consistency).
7. Close with the three highest-impact fixes, one sentence each.

## Example

Input: "review this repo: it has a README, five module dirs, and a docs folder"
Output: Findings list - "FAIL correctness: README links to docs/architecture.md which does not exist"; "WARN orientation: no top-level statement of which module to read first"; "PASS hygiene: directory names follow a consistent NN-topic pattern" - then the top-three fixes.

## Edge cases

- Private or unreachable repository: say so and stop; do not review from memory.
- Very large repository: sample per the procedure (top level plus two files per directory) and state the sample size in the report - never imply a full review of a sampled one.
- The user asks to also fix the findings: this skill reports only; say so and stop.

## Scope

Read-only review against the rubric. No test execution, no dependency checks, no code execution - static reading only.
