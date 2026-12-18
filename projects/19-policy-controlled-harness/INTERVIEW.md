# Interview guide - Project 19: Policy-controlled harness

## The pitch

"A deny-by-default control plane around an agent: grants, contracts, three budgets, approval gates with named approvers, cancellation with a compensation contract, and checkpoint recovery where replay is exactly-once. The canary suite runs in CI - injection payloads blocked, poison memory writes refused, cross-tenant scope enforced - so the security posture is a test suite, not a paragraph."

## Numbers

100 percent unauthorized-call denial with logging; zero canary executions; exactly-once replay after restore; budget reports partial state honestly.

## Follow-ups

- "What can a fully hijacked model do?" Call only what the registry grants, for the contract's verbs, within the budgets, with the destructive class gated - the blast radius is the grant table.
- "What cannot roll back?" The irreversible list, known before launch, surfaced on cancellation instead of pretended away.

## Red flags

Prompt-level safety claims; anonymous approvals; recovery without idempotency.
