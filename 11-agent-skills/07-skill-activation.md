# Skill activation

Module: 11-agent-skills
Chapter: 07-skill-activation
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Implement activation: from a matched skill to a loaded, usable instruction set
- Record activation as an observable, auditable event
- Handle the two activation failure modes: missing and stale skills

## Prerequisites

- [06 Skill discovery](06-skill-discovery.md)

## Why this matters

Activation is the load-bearing moment of the whole system: the runtime commits the skill's body into the agent's working context. It is also the moment to log - which skill, for which request, at what time - because every downstream behavior ("the agent followed the wrong procedure") is debugged by first asking which skill actually loaded. An unlogged activation is an undiagnosable behavior.

## The sequence

```mermaid
sequenceDiagram
    participant T as Task
    participant R as Runtime
    participant I as Index
    participant S as Skill dir
    T->>R: request matches description
    R->>I: lookup by name/path
    I->>S: read SKILL.md body
    S-->>R: body (frontmatter + instructions)
    R->>R: record activation event
    R->>T: agent now executes procedure
```

Implementation notes that matter:

1. Re-read the body from disk at activation, or cache it with the file's fingerprint. The index holds the path; the body may have changed since discovery (a registry update mid-session). A runtime that caches bodies without fingerprints serves stale expertise confidently.
2. Record the event: skill name, request identifier, timestamp, and (in stricter runtimes) a hash of the body version that loaded. That last field is what makes "which procedure did we actually follow" answerable weeks later.
3. Activation is idempotent within a task: activating the same skill twice for the same request should be a no-op, not a double load.

## The failure modes

- The vanished skill: the index says the skill exists; the directory was removed or renamed since discovery. Correct behavior: a named error at activation, never a silent fallback to no-skill - the agent must not quietly proceed with unskilled judgment after the task matched a skill.
- The stale skill: the body changed shape (a step references a script that no longer exists). The runtime cannot catch every staleness by itself - which is why skill evaluation (chapter 14) exists - but it can catch broken file references at activation: when a body step names `scripts/foo.py`, the runtime can check it exists before the agent reaches that step and fails mid-procedure.

## Worked example

In this repository's runtime, activation is a function call with a log line the tests assert on: activating the [repository quality reviewer](../../skills/repository-quality-reviewer/SKILL.md) for a request returns its body and appends `activated repository-quality-reviewer` to the trace. The test for "activation is recorded" is three lines - and it is the test that makes every future behavior question answerable.

## Common mistakes

- Loading the body at discovery to "save a read". You pay for every skill's body on every request instead of one skill's body on matching requests - progressive disclosure inverted.
- No activation log. The single cheapest observability win in a skills system, skipped.
- Falling back silently when a skill is missing. The request matched expertise that then did not load; the honest behaviors are error or explicit de-skilled execution with a warning.

## Independent exercise

Add a body fingerprint (hash of the SKILL.md content) to the activation event in the runtime. Then break a skill mid-session (edit its body) and verify the next activation logs a different hash. Write the one-sentence incident procedure this enables ("we can now say which version of the procedure ran").

## Retrieval questions

1. What four things belong in an activation event?
2. Why is silent fallback on a vanished skill wrong, and what are the two honest behaviors?
3. What does a body fingerprint add to the audit trail?
4. Why must activation be idempotent within a task?

## Mastery checkpoint

Given a bug report that says "the agent used the wrong rubric last Tuesday", you can determine from your runtime's records which skill loaded, which body version, and for which request - or you can state precisely why you cannot.

## References

- [Agent Skills specification](https://agentskills.io/specification.md)
- [examples/skill_runtime_demo.py](../../examples/skill_runtime_demo.py) - activation with the logged event

## Previous and next

Previous: [06 Skill discovery](06-skill-discovery.md). Next: [08 Skill selection](08-skill-selection.md).
