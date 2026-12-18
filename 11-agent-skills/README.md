# 11 - Agent Skills

Skills package expertise: instructions, references, scripts, and templates in a versioned folder an agent loads on demand. This module teaches the format, the runtime behavior, and the engineering discipline - then builds both: an original runtime and five working skills in [skills/](../skills/).

The format taught here is the open Agent Skills specification (agentskills.io, originated by Anthropic): a directory with a `SKILL.md`, YAML frontmatter, and progressive disclosure. The treatment is original; the spec is cited where followed.

## What you will learn

- What a skill is, and how it differs from a tool, a prompt, a workflow, and an agent
- The SKILL.md format: frontmatter fields, validation rules, directory conventions
- Writing instructions agents can actually follow; progressive disclosure and why it saves context
- Discovery, activation, and selection - the three stages every skills runtime implements
- Scripts, references, and assets: what belongs where
- Composition, versioning, registries, and portability
- How to evaluate skills (including activation correctness) and secure them

## Chapters

- [01 Skills vs tools, prompts, workflows, agents](01-skills-vs-tools-prompts-workflows.md) - the boundary that makes skills a distinct concept
- [02 Skill directory structure](02-skill-directory-structure.md) - SKILL.md and the convention directories
- [03 Skill metadata](03-skill-metadata.md) - the frontmatter fields and their constraints
- [04 Writing skill instructions](04-writing-skill-instructions.md) - instructions an agent can execute
- [05 Progressive disclosure](05-progressive-disclosure.md) - the three loading stages and their token economics
- [06 Skill discovery](06-skill-discovery.md) - metadata-only scanning at startup
- [07 Skill activation](07-skill-activation.md) - loading the body when a task matches
- [08 Skill selection](08-skill-selection.md) - one skill, several, or none; ambiguity and conflict
- [09 Scripts, references, and assets](09-scripts-references-assets.md) - the supporting files and their contracts
- [10 Skill composition](10-skill-composition.md) - skills that call skills
- [11 Skill versioning](11-skill-versioning.md) - evolving skills without breaking agents
- [12 Skill registries](12-skill-registries.md) - where skills live at team scale
- [13 Skill portability](13-skill-portability.md) - one skill, many runtimes
- [14 Skill evaluation](14-skill-evaluation.md) - measuring activation, correctness, and drift
- [15 Skill security](15-skill-security.md) - the attack surface of loaded expertise

## The runnable layer

- [skills/](../skills/) - five working example skills (research source organizer, dataset quality auditor, technical documentation generator, repository quality reviewer, structured report validator)
- [examples/skill_runtime_demo.py](../examples/skill_runtime_demo.py) - an original runtime: spec-validation, discovery, selection, activation, execution, with tests in [examples/tests/](../examples/tests/)

## Prerequisites

- [04 Tools and MCP](../04-tools-and-mcp/) (what a tool is) and [03 Agents in practice](../03-agents-in-practice/) (context and prompts at working depth)
- [01 Foundations chapter 06](../01-foundations/06-minimal-agent-without-a-framework.md) helps: the runtime is a loop you have already built once

## Time

1 to 2 weeks at 2 to 3 hours per day, building the runtime and one skill of your own alongside the chapters.

## What is next

[12 Harness engineering](../12-harness-engineering/), where skills meet the control plane that governs what any loaded expertise is allowed to do.
