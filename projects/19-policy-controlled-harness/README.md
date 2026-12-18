# Project 19 - Policy-controlled agent harness

Difficulty: ⭐⭐⭐⭐
Estimated time: 2 weeks
Status: spec (reference implementation: [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py), [examples/agent_security_demo.py](../../examples/agent_security_demo.py))

## Problem

Extend the educational harness into a portfolio-grade control plane for a small multi-tool agent: full grant tables, three budgets, approval gates with approver records, cancellation with the compensation contract, checkpoint recovery, and the injection canary suite from [module 13](../../13-agent-security/) mounted against it in CI.

## Requirements

1. Grants per role and tenant, deny by default, every decision traced with authority.
2. Steps, logical time, and token budgets with designed exhaustion behavior.
3. Approval gates with approver identity, rejection paths, and timeout-default-deny.
4. Cancellation with the three effect classes (safe, compensable, irreversible) and pre-written compensations.
5. Checkpoint/restore with the idempotency memo surviving recovery.
6. Security suite in CI: injection canaries, memory-poison write refusal, cross-tenant scope enforcement - all green.

## Evaluation

Metrics: 100 percent denial-and-logging of unauthorized calls; budget exhaustion reports partial state honestly; canaries: zero payload executions, zero canary phrases in outputs; recovery: exactly-once replay.

## Failure scenarios

Approver missing (timeout-deny); poison memory write from tier-4 content; a grant removed mid-session (next call denied, logged); cancellation during a compensable action.

## Security

This project IS the security artifact: every guarantee has a test. The [capstone](../../assessments/07-capstone.md) accepts it as its harness requirement.

## Extensions

Policy overlays (tighten-only, expiring); a fleet mode with per-tenant bulkheads on paper.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
