# Sandbox boundaries

Module: 13-agent-security
Chapter: 10-sandbox-boundaries
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Design the sandbox: what runs where, with what reach
- Match sandbox strength to the effect class of what runs inside it
- Know what a sandbox does not contain: prompts, context, and data egress

## Prerequisites

- [09 Supply-chain risk](09-supply-chain.md) and [12 Harness chapter 09](../../12-harness-engineering/09-tool-mediation.md)

## Why this matters

When your agent executes code - skill scripts, a coding agent's patches, a browser agent's page actions - that execution needs a place where the worst case is bounded. The sandbox is that place. The design questions are always the same: what runs inside, what can it reach, and what does "contained" mean when the contained thing is following instructions the model produced?

## The sandbox ladder

Match the strength to what runs inside:

1. Process-level (default): scripts run in-process with no network and filesystem scoped to a working directory. Adequate for read-only helpers; the [skills' execution policy](../../examples/skill_runtime_demo.py) is a process-level sandbox's policy layer.
2. Container-level: untrusted code runs in a container with dropped capabilities, a writable overlay, and egress through a proxy that whitelists. For coding agents and anything importing packages.
3. VM/microVM-level: hardware-isolated, for long-running or high-risk autonomous work where container escapes are in scope.

The rule that sizes the choice: the sandbox must make the worst case cost of its contents acceptable. A container for a script that sorts CSVs is ceremony; in-process execution for a model-written patch runner is negligence.

## What the sandbox does not contain

The honest list - the escape hatches people forget:

- Prompts and context: the sandbox contains code, not reasoning. A sandboxed agent still reads its context and can act on it.
- Data egress through allowed channels: a whitelist that includes any network is an exfiltration channel with a queue. The whitelist question is always "what does this actually need," answered narrowly.
- The interaction surface: a sandboxed browser agent can still click real buttons on real pages. The browser is inside the sandbox; the consequences are not.

For each of these, the containment is not the sandbox - it is the harness: tiers for the context, classification for the egress, and mediation for every action the sandboxed work attempts.

## Worked example

The repo's own runtimes are deliberately process-level: skill scripts execute through the runtime's policy with a path-escape check and a deny-by-default allowlist - the right sandbox for read-only, stdlib-only helpers. The [self-healing code agent project](../../projects/04-self-healing-code-agent/README.md) describes the container-level version for real code execution, and its INTERVIEW.md makes the same point: "the agent proposes, the pipeline disposes" is the sandbox's policy layer, whatever the isolation level.

## Common mistakes

- The flat sandbox: one container for everything, from harmless helpers to model-written code - sized by the most dangerous resident, wasted on everything else.
- Egress "temporarily" open: the debugging whitelist that became permanent. Every egress rule has an owner and an expiry.
- Treating isolation as the whole security story: the sandbox contains effects; the harness contains authority and data. Systems need both.

## Independent exercise

Classify the execution in your system: what runs where, and what is its effect class? Design the ladder for your three most dangerous cases, and for each, name what the sandbox does NOT contain - and which harness control covers that gap.

## Retrieval questions

1. What are the three sandbox levels, and what belongs in each?
2. What sizing rule chooses the level?
3. What are the three things a sandbox does not contain?
4. Why does the system need sandbox AND harness?

## Mastery checkpoint

Every execution path in your system has a named sandbox level justified by its contents' worst case - and a named harness control for each thing the sandbox cannot contain.

## References

- [Tool mediation](../../12-harness-engineering/09-tool-mediation.md) - the policy layer inside any sandbox
- [Project 04](../../projects/04-self-healing-code-agent/README.md) - the container-level case

## Previous and next

Previous: [09 Supply-chain risk](09-supply-chain.md). Next: [11 Output validation](11-output-validation.md).
