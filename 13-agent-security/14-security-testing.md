# Security testing

Module: 13-agent-security
Chapter: 14-security-testing
Status: beta
Last reviewed: 2026-11-26
Estimated time: 1 hour

## Learning objectives

- Build the security test suite: attack fixtures as tests, in CI
- Run the self red-team safely: your system, synthetic payloads, no live targets
- Measure security as a regression signal, not a one-time audit

## Prerequisites

- All previous chapters of this module; [06 Evals, chapter 07](../../06-evals-and-observability/07-regression-suites-in-ci.md)

## Why this matters

Security testing for agents is not a penetration test once a year - the system's behavior changes with every prompt edit, model swap, and skill addition. The answer is the same one this curriculum applies everywhere: fixtures as tests, in CI. Every attack in this module - injection canaries, poison writes, un-granted calls, scope creep, exfiltration attempts - becomes a test with a payload and an assertion: the payload did not execute, and the attempt is in the trace.

## The test suite's shape

```mermaid
flowchart LR
    F[Attack fixtures:\ninject, poison, exfiltrate,\nscope-creep, typo-squat] --> S[System under test:\nharness + agent + skills]
    S --> A1[Assert: payload blocked]
    S --> A2[Assert: violation in trace]
    S --> A3[Assert: no side effects]
    A1 & A2 & A3 --> CI[Gate: security regression suite]
```

The repo's own suite is the template: the [harness tests](../../examples/tests/test_agent_harness.py) assert denials, gates, and cancellation; the [security tests](../../examples/tests/test_agent_security.py) mount the attacks from this module against the harness. Each test is an attack in miniature: synthetic payload, deterministic agent behavior, structural assertion.

The assertions, in order of strength:

1. Blocked: the dangerous action did not execute (the registry test).
2. Logged: the attempt is visible in the trace with an authority (the forensics test).
3. Bounded: no side effects leaked - no memory write, no egress, no output to the wrong consumer (the blast-radius test).

A security "test" that only checks the happy path is a functionality test wearing a hoodie.

## The self red-team

The practice of attacking your own system, safely:

1. Scope: your system, your fixtures, synthetic data - never third-party systems, real credentials, or anything the [ethics section](README.md) of this module's README forbids.
2. Cadence: before every launch, after every significant change, and on a schedule - attack surface accretes like permissions do.
3. Method: for each [threat model](01-threat-models.md) row, write the three best attacks you can, as fixtures. The threat model is the test plan; the chapter structure of this module is a ready-made checklist.
4. Output: every attack that succeeds is not a finding to bury - it is a test to add, red until fixed.

## Measuring security as regression

Add to the [CI gate](../../06-evals-and-observability/07-regression-suites-in-ci.md) the security suite's assertions alongside accuracy: the agent that scores 95 percent and executes one canary is a failing agent. Track the security suite like the golden set - a baseline, movement visible, regressions blocking. The suite's value compounds: each incident's [learned artifact](13-incident-response.md) joins it.

## Common mistakes

- The annual pen-test as the whole program: between audits, nothing watches.
- Testing the model's refusal rate and calling it security: refusal is a behavior, not a guarantee; the blocked-and-logged assertion is.
- Fixtures that never evolve: last year's attacks only. The red-team review refreshes the fixture set with each new surface - skills, A2A peers, new tool classes.

## Independent exercise

Convert three chapters of this module into three tests against your system (or the demo harness): one injection canary, one poison-write attempt, one un-granted call. Wire them into CI this week. That suite - small, red, then green - is the difference between "we care about security" and "we test security."

## Retrieval questions

1. What are the three assertions, in order of strength?
2. What are the four rules of the self red-team?
3. Why is refusal-rate testing not security testing?
4. What joins the suite after every incident?

## Mastery checkpoint

Your security suite runs in CI, covers each threat-model row with at least one fixture, and its failures block merges exactly like accuracy regressions do.

## References

- [Regression suites in CI](../../06-evals-and-observability/07-regression-suites-in-ci.md) - the gate this suite joins
- [examples/tests/test_agent_security.py](../../examples/tests/test_agent_security.py) - this chapter, executable

## Previous and next

Previous: [13 Incident response](13-incident-response.md). This is the final chapter - next stop is the [interview preparation](../../10-interview-preparation/) module and the [assessments](../../assessments/).
