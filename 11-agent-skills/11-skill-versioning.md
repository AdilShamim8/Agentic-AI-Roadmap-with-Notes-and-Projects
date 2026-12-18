# Skill versioning

Module: 11-agent-skills
Chapter: 11-skill-versioning
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Version skills so consumers can depend on them
- Evolve a skill without silently changing agent behavior
- Use the spec's `metadata` field and activation fingerprints together

## Prerequisites

- [10 Skill composition](10-skill-composition.md)

## Why this matters

A skill is a dependency: an agent's behavior depends on it, a composed skill depends on it, and a team's eval results were produced against some version of it. The moment a registry has more than one consumer, unversioned edits become silent behavior changes across every agent that loads the skill - the same problem package ecosystems solved with versioning, arriving here through the side door.

## What to version and where

The specification's extension point is `metadata` - string values, so quoted:

```yaml
metadata:
  author: your-org
  version: "1.2.0"
```

Three practices make the field real:

1. Semantic meaning, stated in the skill's README or body header: breaking procedure changes bump major, new steps or capabilities bump minor, fixes to wording bump patch. The number is a promise about compatibility, same as in software.
2. The activation event records it (chapter 07's fingerprint): which version loaded for which request. Without this, "the auditor changed its rubric and our reports changed" is unanswerable.
3. Breaking changes ship as new content with a migration note, not as an in-place edit consumers discover by failure. If step order changed or an output shape moved, the version number must say so.

## The consumer's side

A composed skill or a runtime policy can pin expectations: "this procedure was validated against dataset-quality-auditor 1.x". Pinning strategy, from loose to strict:

- No pin: always the latest. Fine for solo use; the default drift story.
- Major pin: take any 1.x - new features arrive, breaking changes do not. The sensible default for teams.
- Exact pin: this procedure was tested against 1.2.0 only. Right when the consumer is an eval suite or a composed skill reading the output shape.

## Worked example

The runtime in this repository exposes each skill's metadata, and its tests assert that a modified SKILL.md produces a different content fingerprint at activation. Together those two facts are a versioning story: the registry says 1.2.0, and the trace proves which bytes actually loaded. When a user reports "the auditor started flagging empty notes as warnings last week", the answer is a lookup: version in the event, changelog entry in the skill's history, diff between the two.

## Common mistakes

- Unquoted versions (`version: 1.0` parses as a float - and 1.10 sorts before 1.2). The spec's string rule exists for exactly this.
- Editing a shipped skill in place because "it is just wording". Wording is procedure for a literal reader; a rephrased step is a behavior change.
- No changelog inside the skill directory. A version number without a record of what changed is a number, not a version.

## Independent exercise

Take one of the five skills in [skills/](../../skills/) and draft version 1.1.0: add one capability to its body, bump the metadata, and write the three-line changelog entry stating what changed and which consumers (composed skills, evals) should check themselves against it.

## Retrieval questions

1. Where does a skill's version live, and what type must its value be?
2. What does a major bump promise, versus a minor one?
3. What two recorded facts make a behavior-change report answerable?
4. Why is "just wording" never a safe in-place edit?

## Mastery checkpoint

You can evolve a skill across a breaking change so that every consumer can determine, from its own records, whether it was affected.

## References

- [Agent Skills specification - metadata field](https://agentskills.io/specification.md)
- [12 Skill registries](12-skill-registries.md) - where version policy becomes operational

## Previous and next

Previous: [10 Skill composition](10-skill-composition.md). Next: [12 Skill registries](12-skill-registries.md).
