# Interview guide - Project 18: Agent Skills registry

## The pitch

"A spec-conformant skills registry: validation rejects malformed skills at discovery with named errors, selection has three honest outcomes - including 'no match' instead of forcing the nearest skill - and script execution is deny-by-default per skill. The activation golden set runs in CI, so the registry's routing is a tested behavior, not a demo."

## Numbers

Activation accuracy including near-miss rows; zero unauthorized executions; fingerprint movement on edit.

## Follow-ups

- "Why does no-match exist?" Forcing the nearest skill is how an auditor ends up running a validator's procedure - the refusal protects the user.
- "How is a skill hostile?" Instructions plus scripts: the tier system bounds the first, the allowlist bounds the second.

## Red flags

Top-scorer-always selection; silent skipping of invalid skills (the invisible-skill failure).
