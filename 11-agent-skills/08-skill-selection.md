# Skill selection

Module: 11-agent-skills
Chapter: 08-skill-selection
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Implement selection: match a request against the index, deterministically
- Handle the three outcomes: one match, several matches, none
- Avoid the two wrong answers: always-everything and silent-none

## Prerequisites

- [07 Skill activation](07-skill-activation.md)

## Why this matters

Selection decides what the agent becomes for this request. It sits between discovery (the menu) and activation (the commitment), and its quality is measurable: selected skill versus the skill an expert would have chosen. A skills system with weak selection is a library with the books shelved at random - everything is there and nothing is findable.

## Selection mechanisms, from simplest to strongest

1. Keyword overlap. The request's words against each description's words, with the trigger vocabulary doing the work. Deterministic, cheap, explainable - and the right default for a teaching runtime. This repository's runtime scores each skill by overlap between request tokens and description tokens, selects the top scorer, and reports ties.
2. Embedding similarity. The request and descriptions as vectors; nearest wins. Handles phrasing variance ("check my data" matches "validate dataset") at the cost of an embedding call and a less explainable decision.
3. Model-routed selection. The model itself reads the index (stage-1 metadata only) and names the skill. Most flexible, most expensive, least deterministic - and it turns selection into a prompt-engineering problem with the model's reliability as a dependency.

The engineering default: keyword first, embeddings when paraphrase traffic is real, model-routing only when the index outgrows both. Every mechanism must still answer the same three-outcome protocol below.

## The three outcomes

```mermaid
flowchart TD
    Q[Request] --> M{match against index}
    M -- one clear winner --> A[activate it]
    M -- several plausible --> D["disambiguate: ask the user,\n or activate by explicit user reference"]
    M -- none above threshold --> N["no skill: say so,\n execute unskilled or decline"]
```

- One match: activate. The normal path.
- Several matches: this is an index bug surfacing at request time. Two skills whose descriptions both match the same request are overlapping skills (chapter 01's "and also" smell, at scale). The immediate behaviors: ask the user, or honor an explicit reference ("use the dataset auditor"). The durable fix: rewrite the descriptions with mutual exclusions, or merge the skills.
- No match: the honest answer is "no skill loaded for this" plus either unskilled execution with a caveat, or a decline for tasks where unskilled execution is dangerous. The dishonest answer - silently running the nearest thing - is how an agent ends up auditing a file with the report validator's procedure because "validate" appeared in both.

## Worked example

The runtime's selection, tested in [examples/tests/test_skill_runtime.py](../../examples/tests/test_skill_runtime.py):

- "Please check this CSV for problems" selects `dataset-quality-auditor` (check, csv, problems against its description triggers).
- "Organize my research sources by topic" selects `research-source-organizer`.
- "Fix my broken code" selects nothing: no skill promises repair, so the runtime reports no match instead of forcing the closest one.

The no-match test is the one that protects users: forcing a selection below threshold is a policy decision, and the runtime's policy is to surface it rather than paper over it.

## Common mistakes

- Thresholdless matching: always pick the top scorer even at zero overlap. This is the "nearest thing" failure from above.
- Selection by body search: scanning bodies at selection time is stage-2 loading for every candidate - progressive disclosure defeated at the busiest moment.
- Not logging the choice: selected skill, runner-up, and score. When a user says "it used the wrong skill", the log turns a debate into a lookup.
- Treating multi-match as an error to suppress instead of a description bug to file.

## Independent exercise

Write five requests: two that should select each of two skills you have, one that should select neither, one phrased as a paraphrase (tests keyword limits), one with an explicit skill reference. Run them against the runtime and record the outcomes. For every wrong outcome, decide: description fix, threshold fix, or mechanism upgrade - and write the one-line rationale.

## Retrieval questions

1. What are the three selection mechanisms and their trade-offs?
2. What are the three outcomes, and what is the correct behavior for each?
3. Why is thresholdless top-scorer selection dangerous?
4. What belongs in a selection log entry?

## Mastery checkpoint

You can implement keyword selection with the three-outcome protocol, and you can defend why its "no match" branch is the one that most protects the user.

## References

- [Agent Skills specification](https://agentskills.io/specification.md)
- [examples/skill_runtime_demo.py](../../examples/skill_runtime_demo.py) - selection implemented and tested

## Previous and next

Previous: [07 Skill activation](07-skill-activation.md). Next: [09 Scripts, references, and assets](09-scripts-references-assets.md).
