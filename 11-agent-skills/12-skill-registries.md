# Skill registries

Module: 11-agent-skills
Chapter: 12-skill-registries
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Run skills from a shared registry instead of a personal directory
- Define the registry's operating rules: ownership, review, distribution
- Connect the registry to CI so invalid skills cannot ship

## Prerequisites

- [11 Skill versioning](11-skill-versioning.md)

## Why this matters

One engineer's skills directory is personal; a team's is infrastructure. The moment two agents share a skills root, the registry question arrives: who may add skills, who reviews them, how they distribute, and what stops a broken or malicious skill from loading everywhere. Skills are executable expertise - a registry that accepts anything is a supply-chain surface (chapter 15 covers the security half).

## Registry shapes

- The directory registry: a git repository of skill directories; runtimes discover by pointing at a clone. The simplest and most common - this repository's [skills/](../../skills/) is exactly this shape. Distribution is `git pull`; versioning is commits and tags; review is pull requests.
- The packaged registry: skills distributed as archives (or installed via package managers), installed into a local directory by name and version. Adds install/upgrade semantics; right when skills come from outside the organization.
- The service registry: an index service runtimes query, returning metadata and a content location. Needed at fleet scale with central policy; overkill below that.

The directory registry is the right default: it inherits the entire review and audit machinery a team already has. Do not build a service registry before the directory one has actual pain.

## The operating rules

Whatever the shape, a registry needs four rules, or it rots:

1. Ownership: every skill has a named owner in its `metadata`. Unowned skills are abandoned skills, and abandoned expertise is worse than none - it activates confidently with stale procedures.
2. Review: changes to a shared skill go through the same review as code - because they are code, plus instructions. The review checks the two things machines cannot: is the procedure correct, and does the description honestly describe it.
3. Validation in CI: the discovery scan runs on every change; an invalid skill fails the build. This repository's tests do exactly this - malformed skills are test fixtures that must be rejected.
4. Deprecation, not deletion: consumers may still pin old versions; a removed skill breaks them loudly. Mark deprecated in description and metadata, wait a stated window, then remove.

```mermaid
flowchart LR
    C[Change to skill] --> R[Pull request review]
    R --> V[CI: validate + tests]
    V -- fail --> R
    V -- pass --> M[Merge: registry updated]
    M --> A[Agent runtimes discover on pull]
```

## Worked example

This repository is a small registry: five skills, each with an owner field, validated by the runtime's tests on every CI run. The pattern scales: a team's registry is the same directory plus branch protection. The interesting moment to watch is the first time someone proposes a skill whose description overlaps an existing one - the registry's review is where the "and also" smell gets caught, because the reviewer sees both descriptions side by side.

## Common mistakes

- The junk drawer: anyone may push anything; discovery returns thirty skills, twenty unowned; selection quality collapses under overlap.
- No CI validation - the reject-loudly policy from chapter 06, but nobody listens because nothing runs it.
- Registry without usage data: which skills activate, for which tasks, with what outcomes? Without activation logs, the team prunes the wrong skills.

## Independent exercise

Draft the registry rules for a five-person team: where the registry lives, the four operating rules with names attached, and the deprecation window. Then write the two-sentence policy a new skill must satisfy to be admitted - the sentence you would actually enforce in review.

## Retrieval questions

1. What are the three registry shapes, and which is the right default?
2. Name the four operating rules and what each prevents.
3. Why deprecate rather than delete?
4. What is the junk-drawer failure mode?

## Mastery checkpoint

You can stand up a directory registry with validation in CI and an admission policy you would actually enforce in review.

## References

- [skills/](../../skills/) - a working directory registry with tests
- [Harness engineering](../12-harness-engineering/) - fleet-scale policy for what registries feed

## Previous and next

Previous: [11 Skill versioning](11-skill-versioning.md). Next: [13 Skill portability](13-skill-portability.md).
