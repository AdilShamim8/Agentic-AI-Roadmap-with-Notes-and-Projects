# Incident response for agents

Module: 13-agent-security
Chapter: 13-incident-response
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Run the agent incident protocol: detect, contain, investigate, recover, learn
- Use the trace as the incident's primary evidence
- Write the runbook entry before the incident that needs it

## Prerequisites

- [12 Harness chapters 10-12](../../12-harness-engineering/10-runtime-steering-and-cancellation.md) - the verbs and records this protocol uses

## Why this matters

Agent incidents are different from software incidents in one way that matters: the system can be doing something its own operators did not specify, because the behavior came from a prompt, a retrieved document, or a poisoned memory. The response protocol is therefore built around a question classical incidents do not ask: what was the agent reading, and who wrote it? Every step of this chapter assumes the harness from module 12 exists - the verbs, the records, and the [trace](../../12-harness-engineering/11-audit-logging-and-traces.md).

## The protocol

```mermaid
flowchart TD
    D[Detect:\nanomaly alert or canary] --> C[Contain:\nquarantine the run,\nnot the service]
    C --> I[Investigate:\ntrace + memory ledger\nanswer the four questions]
    I --> R[Recover:\ncompensate, tombstone,\nrestore from checkpoint]
    R --> L[Learn:\nnew canary, new gate,\nrunbook update]
```

1. Detect. The detectors are the [observability stack](../../06-evals-and-observability/): canary trips, refusal-rate jumps, step-count drift, escalation anomalies. The detection quality determines the incident's size.
2. Contain. The [intervention verbs](../../12-harness-engineering/10-runtime-steering-and-cancellation.md) in order: block the tool class, quarantine the run (outputs and memory writes held), then quarantine the pattern - the same skill, the same source document, the same tenant across the fleet. Containment is scoped; shutting down the whole service is the last resort, not the first instinct.
3. Investigate. The [four incident questions](../../12-harness-engineering/11-audit-logging-and-traces.md) from the trace: what did it do, why did it do it, what did it read, who let it. The memory ledger answers "since when has it believed this" for poisoning cases. Evidence is preserved because containment quarantined rather than killed.
4. Recover. Compensate the [compensable](../../12-harness-engineering/12-checkpointing-recovery-and-compensating-actions.md) effects, surface the irreversible list to humans, tombstone the poisoned memory, and restore affected work from checkpoints with the poisoned context excluded.
5. Learn. Every incident produces at least one durable artifact: a new canary in the eval corpus, a new gate, a tightened grant, a runbook entry. An incident that produces no artifact will recur.

## The runbook entry

Written in advance, per incident class, executable half-asleep: symptom table (what the dashboard shows), first three commands (block, quarantine, capture trace), the escalation path (who, at what severity), and the decision rules (when to compensate vs when to wait). The [production runbooks](../../08-production/runbooks/) hold the general form; this chapter's entry template adds the agent-specific line: "check what the run was reading."

## The blame question

Incidents in agentic systems involve a model, prompts, retrieved content, skills, tools, and humans - and the postmortem's job is mechanism, not blame. The trace's authority field answers "which control decided this" without a name attached; the fix lands in the control, not in a person's performance review. Teams that blame the model learn nothing - the model is a component; the controls are the system.

## Common mistakes

- Killing the run and losing the evidence - restart-as-response, [quarantine's opposite](../../12-harness-engineering/13-failure-isolation-and-fleets.md).
- Investigating the code when the behavior came from context: the diff is clean because the change was in a retrieved document.
- The learning step skipped: no canary, no gate, no runbook update - the same incident, again, next quarter.

## Independent exercise

Run a tabletop: inject a hostile document into a copy of the security demo (or your system), trip the canary, and walk the five protocol steps with your actual tooling. Time each step. The step that takes longest is where your incident response needs engineering - most teams find it is containment.

## Retrieval questions

1. What are the five protocol steps, in order?
2. What is the agent-specific investigation question?
3. Why must containment quarantine rather than kill?
4. What artifact must every incident produce?

## Mastery checkpoint

You have run the tabletop on your own system, and each protocol step mapped to a real command you have actually executed - not a paragraph in a document.

## References

- [Runtime steering](../../12-harness-engineering/10-runtime-steering-and-cancellation.md) - the containment verbs
- [Audit traces](../../12-harness-engineering/11-audit-logging-and-traces.md) - the evidence
- [examples/agent_security_demo.py](../../examples/agent_security_demo.py) - the tabletop, safely

## Previous and next

Previous: [12 Human oversight](12-human-oversight.md). Next: [14 Security testing](14-security-testing.md).
