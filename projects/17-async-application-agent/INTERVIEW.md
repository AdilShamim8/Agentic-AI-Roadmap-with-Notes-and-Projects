# Interview guide - Project 17: Asynchronous application agent

## The pitch

"Background jobs with checkpointed durable state: a worker that dies mid-job resumes from its last completed step and finishes exactly once - the idempotency key makes replay safe. Progress events stream so operators see live state, and time budgets cancel stuck jobs with the cancellation contract."

## Numbers

Exactly-once completion under injected crashes (100 percent); resume latency from checkpoint; throughput.

## Follow-ups

- "Why checkpoint a background job?" Resume beats restart: the user's job finishes and the bill does not double - idempotency keys are the whole trick.
- "What cannot roll back?" The three-class list: safe, compensable, irreversible - written before launch.

## Red flags

Restart-as-recovery; progress visible only in logs nobody watches.
