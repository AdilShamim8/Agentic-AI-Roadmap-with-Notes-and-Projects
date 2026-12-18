# Skills vs tools, prompts, workflows, agents

Module: 11-agent-skills
Chapter: 01-skills-vs-tools-prompts-workflows
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Define a skill precisely: packaged expertise loaded on demand
- Distinguish skills from the four neighbors they get confused with
- Decide, for a given need, which of the five mechanisms to reach for

## Prerequisites

- [01 What is agentic AI](../../01-foundations/01-what-is-agentic-ai.md) and [04 Tools and MCP, chapter 01](../../04-tools-and-mcp/01-tool-design.md)

## Why this matters

"Skill" is used loosely in the field: sometimes a tool, sometimes a prompt, sometimes a workflow. Engineering a skills system requires the precise version: a skill is a directory of instructions and supporting files, with metadata, that an agent loads when a task matches - not code the agent executes blindly, and not a prompt the developer writes per request. The distinction decides your architecture: tools extend what an agent can do, skills extend what it knows how to do.

## The five mechanisms

```mermaid
flowchart LR
    P[Prompt] -->|"what to say"| A[Agent]
    T[Tool] -->|"what it can call"| A
    S[Skill] -->|"what it knows how to do"| A
    W[Workflow] -->|"what runs in what order"| A
    subgraph SKILL [A skill]
        M[SKILL.md metadata] --- I[Instructions] --- R[References and scripts]
    end
    S -.loaded on demand.-> SKILL
```

- A prompt is developer-authored text that shapes one model call. It is written per request or per step, lives in your codebase, and is always loaded when the step runs.
- A tool is a function with a schema the model can call. Tools are executable capability; the agent decides when to call them at runtime. Tools do not carry procedure or judgment - they carry an interface.
- A workflow is a graph that fixes the order of steps. It encodes control flow you have decided in advance; it does not adapt, and it does not carry instructions into a model's context.
- An agent is the model-plus-loop that decides. It consumes prompts, calls tools, runs inside workflows.
- A skill is packaged expertise: instructions (the SKILL.md body), references, scripts, and templates, plus metadata that lets the agent know when to load it. It is loaded on demand - which is the property none of the other four have.

The test question: where does the knowledge live, and when does the model see it? Prompt: in code, always. Tool: behind an interface, never (the model sees only the schema). Skill: in a folder, only when relevant. That third answer is the entire point of the format.

## Worked comparison

Your support agent must process refund requests for three jurisdictions, each with different rules and forms.

- Prompt-shaped solution: paste all three jurisdictions' rules into the system prompt. Every call pays for all of them; a fourth jurisdiction triples the maintenance pain.
- Tool-shaped solution: `compute_refund(policy, order)` - code the rules. Right when the rules are algorithmic; wrong when they are judgment ("consider goodwill credit when...").
- Workflow-shaped solution: route each jurisdiction to a fixed subgraph. Right when the steps differ; overkill when only the knowledge differs.
- Skill-shaped solution: one skill per jurisdiction - `refund-policy-eu`, `refund-policy-us`, `refund-policy-uk` - each with instructions, the current form template, and a checklist. The agent loads exactly the one the request needs. Adding a jurisdiction is adding a directory, not editing a prompt or redeploying.

The skills version wins on token economics (metadata only, until relevant), on ownership (a domain expert can edit the skill without touching the agent code), and on auditability (which skill was loaded for which request is a fact you can log). It loses when the "expertise" is really an algorithm - that belongs in a tool.

## Common mistakes

- Encoding procedure that never changes as a skill when it should be a tool: if it is the same every time, it is code.
- Skills as prompt dumps: moving your 3,000-word system prompt into SKILL.md changes nothing if it always loads. The value is in the conditional load.
- One mega-skill. If the description must say "and also", it is two skills - discovery cannot route on "and also".
- Confusing skill selection with tool calling. Selection happens before and around the loop; tool calls happen inside it.

## Independent exercise

Take your day job and list five pieces of expertise your team keeps re-explaining. Classify each: prompt, tool, workflow, or skill - with one sentence on the property that decides it. If fewer than two come out as skills, note what your context looks like instead; that is a finding about your architecture, not a failure of the exercise.

## Retrieval questions

1. A skill differs from a prompt in which two properties?
2. When is an algorithmic rule a tool rather than a skill?
3. Why does "and also" in a description signal a split?
4. Which mechanism carries the when-to-load metadata, and which carries the how-to-run interface?

## Mastery checkpoint

You can classify a given need into the right mechanism and defend the choice by the two properties that matter: where the knowledge lives, and when the model sees it.

## References

- [Agent Skills specification](https://agentskills.io/specification.md) - the format this module implements
- The five example skills in [skills/](../../skills/) - one per pattern this chapter distinguishes

## Previous and next

Previous: [Module 04 Tools and MCP](../../04-tools-and-mcp/). Next: [02 Skill directory structure](02-skill-directory-structure.md).
