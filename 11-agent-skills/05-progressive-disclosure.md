# Progressive disclosure

Module: 11-agent-skills
Chapter: 05-progressive-disclosure
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Explain the three loading stages and what each costs in tokens
- Design a skill so each stage answers a different question
- Measure the context savings on a real skill set

## Prerequisites

- [04 Writing skill instructions](04-writing-skill-instructions.md)

## Why this matters

An agent with forty skills cannot load forty instruction bodies per request - the context window is gone before the task starts. Progressive disclosure is the mechanism that makes large skill libraries affordable: load the smallest summary first, add detail only on evidence of relevance, and open supporting files only when the procedure calls for them. Every stage boundary is a token decision.

## The three stages

```mermaid
flowchart LR
    A["Stage 1: Discovery\nname + description\n(~100 tokens per skill)"] -->|"task matches description"| B["Stage 2: Activation\nfull SKILL.md body\n(< 5000 tokens)"]
    B -->|"step needs detail or code"| C["Stage 3: Resources\nreferences, scripts, assets\n(as needed)"]
    A -.no match.-> X["never loaded"]
```

- Stage 1, discovery, happens at startup: every skill contributes only its `name` and `description` - roughly 100 tokens each. Forty skills cost about 4,000 tokens, permanently, at the index level.
- Stage 2, activation, happens when a task matches a description: the full SKILL.md body loads. This is the jump that matters - from 100 tokens to the whole body - and it only happens for the matched skill.
- Stage 3, resources, happens when a body step references a file: the script runs, the reference opens, the template is read. Bulk that is used sometimes lives here, not in the body.

The design discipline falls out of the numbers: the description must be complete enough for routing; the body must be complete enough for execution without the references; the references must be deep enough that the body never needs to guess.

## Worked example: the token arithmetic

Take the repository's five skills. Loading everything (bodies plus references plus scripts as text) would cost on the order of ten thousand tokens. With progressive disclosure, a request that matches only the [research source organizer](../../skills/research-source-organizer/SKILL.md) pays: five descriptions at discovery (about 500 tokens), one body at activation (a few hundred), and one reference file only if the request is about citation formats. The other four skills cost nothing beyond their index lines.

The failure mode to internalize: a skill whose body contains its reference material saves a stage-3 load and pays it on every activation - across a month of traffic, that trade is almost always wrong for anything the procedure does not need every time.

## Common mistakes

- The always-relevant mega-skill: one skill with everything, activated by any request. Progressive disclosure has been defeated by design; the skill is a system prompt wearing a SKILL.md.
- Splitting too far: ten skills each 30 lines, all activated together by overlapping descriptions. Stage 2 then loads ten bodies. The unit of thought should be one skill.
- Reading references into the body "to be safe". Every loaded-but-unused token is budget the next request still pays for (in most runtimes, within the same conversation).

## Independent exercise

Instrument the runtime in [examples/skill_runtime_demo.py](../../examples/skill_runtime_demo.py) mentally (or by adding a counter): log what loads at each stage for the request "check this CSV for problems and organize my sources". Predict the stage-2 loads before running - if you predicted two, note what in the two descriptions made both match, and fix the overlap.

## Retrieval questions

1. What loads at startup, and what does it cost per skill?
2. Which stage is the big jump, and what triggers it?
3. Where does bulk material used only sometimes belong, and why?
4. What is the failure when ten small skills all activate together?

## Mastery checkpoint

You can take any skill directory and place every byte into the stage where it is cheapest, and defend the placement with the arithmetic.

## References

- [Agent Skills specification - progressive disclosure](https://agentskills.io/specification.md)

## Previous and next

Previous: [04 Writing skill instructions](04-writing-skill-instructions.md). Next: [06 Skill discovery](06-skill-discovery.md).
