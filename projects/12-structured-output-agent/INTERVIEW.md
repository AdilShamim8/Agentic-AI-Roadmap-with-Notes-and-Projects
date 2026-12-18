# Interview guide - Project 12: Structured-output agent

Status: beta | Related: [project README](README.md)

## The pitch

"An intake agent whose outputs are schema-invalid exactly never: schema-constrained generation, a validator with machine-readable errors, and a retry policy that escalates rather than loops. Twenty-email golden set, three borderline rows that escalate by design - escalation as success is the part interviewers remember."

## The whiteboard script

Draw the pipeline: text in, constrained call, validator, one of three exits (valid, retried-valid, escalated-with-errors). Annotate the enum as the injection tripwire and the retry counter as the cost control.

## The numbers you quote

- Schema validity: 100 percent (the point of the project).
- Field-level accuracy on the clean fifteen.
- Escalation rate on borderline rows: 3/3, framed as designed success.

## The follow-ups

- "Why not just retry until it validates?" Cost and experience: one structured retry with the error fed back fixes the fixable; the rest are genuinely ambiguous and need a human.
- "What happens with hostile input?" The enum rejects it - free text is data; the schema is the boundary.
- "How would this scale?" Batch mode changes nothing structurally: per-email schema, per-email validation, queue the escalations.

## The red flags

- "The prompt says always respond in JSON" as the whole answer - the schema must be enforced at decode time.
- Retry loops with no counter.
- Escalations treated as failures in the metrics.
