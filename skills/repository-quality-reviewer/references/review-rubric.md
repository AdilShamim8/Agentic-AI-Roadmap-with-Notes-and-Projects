# Review rubric

The five categories the repository quality reviewer scores. Each rating carries one line of evidence from the sample actually read - a rating without evidence is discarded in review.

## Priority 1 - Correctness

Claims the repository makes that its own files contradict.

- FAIL: a documented file, link, or command that does not exist; a stated count that the tree contradicts ("nine modules" over ten directories); instructions that fail when followed.
- WARN: statements true at some past state ("coming soon" items that shipped); version claims without a source.
- PASS: sampled claims check out against the files.

Rationale: correctness failures cost readers trust in everything else; they are the only findings that can be objectively false rather than debatable.

## Priority 2 - Orientation

Can a newcomer start, unaided?

- FAIL: no README, or a README that does not state what the repository is in its first screen.
- WARN: an entry point exists but prerequisites or setup are missing or stale.
- PASS: what it is, what you need, how to start - all present and current.

## Priority 3 - Hygiene

Naming, structure, consistency.

- FAIL: duplicate content maintained in two places; directories whose names encode no meaning.
- WARN: inconsistent file naming across siblings (mixed conventions); stray artifacts (editor configs, build outputs) tracked in the tree.
- PASS: consistent naming, no strays, obvious place for everything.

## Priority 4 - Documentation depth

Each unit teaches, not just labels.

- FAIL: stub files or empty sections presented as content.
- WARN: headings without bodies on the sampled files.
- PASS: sampled files deliver on their titles.

## Priority 5 - Maintenance signal

Will this repository survive its owner's vacation?

- FAIL: no license on public code; no contributing guidance for what clearly accepts contributions.
- WARN: contributing guidance that contradicts the observed commit style.
- PASS: license, guidance, and history tell the same story.

## Scoring discipline

1. Evidence or it did not happen: every rating names the file and line-adjacent fact.
2. Sample honesty: the report states what was sampled; findings never generalize beyond the sample without saying so.
3. No style opinions: formatting preferences are not findings. A finding must map to a category and a consequence.
4. Dead internal links are always FAIL correctness - the one bright line in this rubric, because a link is a promise the tree either keeps or does not.
