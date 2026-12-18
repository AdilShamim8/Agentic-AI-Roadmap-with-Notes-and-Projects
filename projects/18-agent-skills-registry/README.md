# Project 18 - Agent Skills registry

Difficulty: ⭐⭐⭐
Estimated time: 1-2 weeks
Status: spec (reference implementation: [examples/skill_runtime_demo.py](../../examples/skill_runtime_demo.py) + [skills/](../../skills/))

## Problem

Build and operate a skills registry: spec-validated discovery, keyword selection with the three-outcome protocol, activation with fingerprints, guarded script execution, and an activation golden set in CI - then write two original skills of your own for a domain you know.

## Requirements

1. Discovery that validates against the [Agent Skills spec](https://agentskills.io/specification.md) and rejects malformed skills with named errors.
2. Selection with no-match and ambiguity outcomes - no forced top-scorer.
3. Activation events with version and fingerprint.
4. Execution policy: per-skill script allowlist, path-escape check, fail-closed.
5. Two original skills (your domain) following [module 11's](../../11-agent-skills/) chapters 02-04.
6. Tests: validation rejections (name/dir mismatch, bad metadata type), the three selection outcomes, fingerprint change on edit, unauthorized execution denied, activation golden set green.

## Evaluation

Activation accuracy on a 20-row golden set (including near-miss rows); execution correctness per skill on fixture inputs; zero unauthorized script executions.

## Failure scenarios

Two skills with overlapping descriptions (ambiguity surfaced, not suppressed); a skill edited mid-session (fingerprint moves); a missing script (activation-time check).

## Security

The [four defenses](../../11-agent-skills/15-skill-security.md): provenance, validation, scoping, audit - each with a test.

## Extensions

Embedding-based selection; a registry README with the operating rules from [chapter 12](../../11-agent-skills/12-skill-registries.md).

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
