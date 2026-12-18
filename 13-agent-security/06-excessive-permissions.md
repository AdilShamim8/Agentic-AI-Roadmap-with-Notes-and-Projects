# Excessive permissions and unauthorized execution

Module: 13-agent-security
Chapter: 06-excessive-permissions
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Find the permission grants nobody uses on purpose but attackers use on accident
- Measure blast radius as the product of grants, not a feeling
- Run the permission review: the table, the why, the expiry

## Prerequisites

- [12 Harness chapter 02](../../12-harness-engineering/02-agent-identity-and-least-privilege.md)

## Why this matters

Unauthorized execution rarely begins with an exploit; it begins with a grant that was too broad on day one - the admin service account, the wildcard tool scope, the credential that can reach every tenant. The attacker's job is to find the gap between the permissions the agent needs and the permissions it holds. The defender's job is to close it before launch, not to notice it in the incident review.

## The three sources of excess

1. Development convenience: "give it everything, we will tighten later." Later is a mythical place; production runs on development grants.
2. Copy-paste roles: the new agent gets the old agent's credentials because it was faster than thinking about what the new agent actually does.
3. Scope creep by accretion: each feature adds a grant; no feature ever removes one. Two years later the "support agent" can write to billing.

## Measuring blast radius

Blast radius is enumerable, not vibes: for each identity, the product of (tools callable) x (tenants reachable) x (data classes touchable) x (actions irreversible). The review exercise is mechanical:

1. The table: every identity, every grant, every scope - the artifact from [harness chapter 02's exercise](../../12-harness-engineering/02-agent-identity-and-least-privilege.md).
2. The why: for each row, the feature that requires it. No feature, no grant - "just in case" is not a reason, it is an incident waiting for a timeline.
3. The expiry: when was this grant last used? The trace answers. Grants unused for a window are removed, not celebrated as headroom.

## Unauthorized execution, prevented

The unauthorized-execution test is the registry's own test suite: for every tool, the identity that should not call it, attempted and denied. The [harness tests](../../examples/tests/test_agent_harness.py) assert denials by default - the same pattern, applied to your real system, is the permission regression gate. The failure mode to design against: a new tool added to the registry without grants, silently inheriting ambient authority because the runtime defaults to allow - the harness defaults to deny for exactly this reason.

## Common mistakes

- Reviewing permissions at launch, once. Grants accrete; the review is a schedule, not an event.
- Testing only that authorized things work - never that unauthorized things fail. The second half is the security test.
- Confusing "the agent never calls it" with "the agent cannot call it". The first is a behavior observation; the second is the only guarantee.

## Independent exercise

Build the blast-radius product for your agent: tools x tenants x data classes x irreversible actions. Write the number down. Then remove one grant - the least-justified row - and write the new number. That ratio is what one line of least privilege bought you.

## Retrieval questions

1. What are the three sources of excessive permissions?
2. What is the blast-radius product, and why enumerate it?
3. What are the three steps of the permission review?
4. Why is "never calls it" not a control?

## Mastery checkpoint

Your system's permission table exists, every row has a feature and a last-used date, and the unauthorized-execution half of the test suite passes.

## References

- [Agent identity and least privilege](../../12-harness-engineering/02-agent-identity-and-least-privilege.md)
- [examples/tests/test_agent_harness.py](../../examples/tests/test_agent_harness.py) - the deny-half pattern

## Previous and next

Previous: [05 Memory poisoning](05-memory-poisoning.md). Next: [07 Data leakage and credential protection](07-data-leakage-and-credentials.md).
