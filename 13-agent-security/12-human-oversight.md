# Human oversight as a control

Module: 13-agent-security
Chapter: 12-human-oversight
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Design oversight that scales: sampling, thresholds, and escalation
- Keep approvers effective: attention is the scarce resource
- Know when oversight is the wrong control

## Prerequisites

- [12 Harness chapter 05](../../12-harness-engineering/05-approval-gates.md)

## Why this matters

Human oversight is the control everyone asks for after the incident and the one everyone silently bypasses before it: rubber-stamped approvals, unreviewed queues, the "we have a human in the loop" that consists of one exhausted person clicking yes. Oversight is a resource - attention - and like any resource it is allocated well or wasted. This chapter is about spending it where it buys the most safety.

## The oversight patterns

1. Gates (per action): the [approval gate](../../12-harness-engineering/05-approval-gates.md) - the strongest, most expensive oversight. Reserved for the destructive class; its cost is approver attention, so its budget is small by design.
2. Sampling (post action): a fraction of completed runs is reviewed - 2 percent of reads, 20 percent of first-time actions, 100 percent of a new tool's first week. Catches patterns gates never see; the [continuous-improvement loop](../../08-production/07-continuous-improvement.md) is the operational home.
3. Thresholds (statistical): oversight triggered by deviation, not by schedule - refusal rate jumps, cost per run up, step counts drifting. The [observability](../../06-evals-and-observability/) chapters supply the detectors; oversight is what they trigger.
4. Escalation (event-driven): the agent itself, or a downstream validator, flags for review - uncertainty, drift, a [canary](03-indirect-injection.md) tripped. The cheapest oversight per unit of safety: the system asks for help only when help is needed.

## Keeping approvers effective

The failure mode of every oversight system: the approver becomes a formality. The defenses:

- Structured proposals: approval on a one-line risk statement with the [structured proposal format](../../12-harness-engineering/05-approval-gates.md), not a wall of context. Attention spent understanding is attention not spent rubber-stamping.
- Skin in the record: the approver's identity is on the decision. Named approvals get read; anonymous ones get clicked.
- Reversal drills: the [compensating action](../../12-harness-engineering/12-checkpointing-recovery-and-compensating-actions.md) path is rehearsed, so "yes" is a decision, not a bet that nothing will go wrong.
- Honest budgets: if the queue exceeds the approvers, the system degrades to gates-off or runs-stop - never to gates-bypassed. Which one is a policy decision made in advance.

## When oversight is the wrong control

For high-volume, low-risk actions, gates are security theater - the rubber stamp that lets everyone feel the system is safe. The right control there is the rest of this module: scopes, budgets, validation, sampling. Oversight belongs where the failure is expensive and the machine cannot yet judge it; everywhere else, the machine's controls plus statistical oversight do the job.

## Common mistakes

- Oversight as the only control: "a human reviews everything" - until volume triples and the review becomes a scroll.
- The unmeasured control: no metric on gate decisions (approval rate, reversal rate, time-to-decision). Unmeasured oversight decays silently into ceremony.
- Reviewing the agent, never the reviewers: approval patterns - who approves fastest, who reverses least - are also a security signal.

## Independent exercise

Write the oversight budget for your system: how many gate decisions per week your approvers can genuinely make, and how that number is spent across the destructive class. If the honest number is lower than what your current gating demands, which actions move to sampling - that decision, written down, is the chapter applied.

## Retrieval questions

1. What are the four oversight patterns, and what does each cost?
2. What are the four defenses against rubber-stamping?
3. What happens when the approval queue exceeds approver capacity - and who decided that?
4. When is oversight the wrong control?

## Mastery checkpoint

Your oversight allocation is a written budget with a metric attached - and you can say which pattern covers each class of action and why.

## References

- [Approval gates](../../12-harness-engineering/05-approval-gates.md) - the per-action pattern
- [Graduated autonomy](../../12-harness-engineering/03-graduated-autonomy.md) - where each rung's oversight lives

## Previous and next

Previous: [11 Output validation](11-output-validation.md). Next: [13 Incident response](13-incident-response.md).
