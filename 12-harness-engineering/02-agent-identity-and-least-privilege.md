# Agent identity and least privilege

Module: 12-harness-engineering
Chapter: 02-agent-identity-and-least-privilege
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Give every agent task an identity, and make every check identity-aware
- Build a deny-by-default tool registry
- Avoid the ambient-authority trap that makes least privilege impossible

## Prerequisites

- [01 Harness vs framework](01-harness-vs-framework.md)

## Why this matters

An agent without identity is a process holding your credentials. The moment one agent runs two tasks - a read-only summary and a refund workflow - the union of what both tasks need becomes what the agent can do at all times. Identity is how the harness scopes authority to the task: who is asking, on whose behalf, and therefore what may happen. Least privilege is not a posture you request; it is the default the registry enforces when nothing grants more.

## Identity, at three levels

1. The agent's identity: which deployed system is this - the support agent, the research agent? Determines its baseline tool set.
2. The task's identity: which delegated unit of work, on behalf of which user or tenant? Determines the session's scope - the customer whose orders may be read.
3. The credential's identity: which short-lived token, issued to which task, expiring when? Determines what actually authenticates at the boundary.

The check in the tool registry is always the same shape: does this task identity hold a grant for this tool, with these arguments, against this tenant? The demo harness implements it as a lookup: no grant, no execution - and the lookup failure is logged, not swallowed.

## Deny by default

```mermaid
flowchart LR
    C[Agent proposes tool call] --> G{Grant exists?}
    G -- no --> D["Deny + log\n(the default path)"]
    G -- yes --> S{Scope matches?\ntenant, identity, args}
    S -- no --> D
    S -- yes --> E{Budget and approval ok?}
    E -- no --> D
    E -- yes --> X[Execute + log]
```

The registry holds grants, not bans. A list of forbidden things fails open the first time someone adds a tool and forgets the list; a list of allowed things fails closed on the same mistake. This is the same direction as [skills' allowed-tools](../../11-agent-skills/15-skill-security.md) - a request, not a grant - and as the MCP server boundary in [04 Tools and MCP](../../04-tools-and-mcp/03-mcp-servers.md).

## The ambient-authority trap

The classic failure: the agent runs with the developer's credentials, or with a service account that can do everything, "just to get it working." Then every tool can touch every tenant, every file, every API - and no harness can scope it, because the authority is ambient, not task-bound. Escape routes:

- Issue per-task credentials, however thin: a token minted for the run, carrying the tenant and the grants.
- Where a real credential boundary is impossible (local demo), simulate the boundary in the registry - the demo harness does exactly this, so the discipline is teachable keylessly.
- Audit for ambient authority in review: "which credential does this agent hold, and what is its scope?" is a launch-blocking question.

## Common mistakes

- One admin service account for all agents. The blast radius of any compromise is the whole system.
- Tenant scoping in prompts ("you are serving tenant X"). The registry, not the context, decides whose data a tool touches.
- Grants that never expire. Tasks end; credentials should too - the expiry forces the re-check that catches scope creep.

## Independent exercise

Write the grant table for a support agent: five tools (read order, read policy, start return, issue refund, escalate), three task types (answer questions, process returns, handle escalations), and one rule (refunds over the threshold require a human). Every cell says allow or deny. Then mark the cells your current system enforces in code - the unmarked cells are your harness backlog, itemized.

## Retrieval questions

1. What are the three identity levels, and what does each determine?
2. Why do grants fail closed where bans fail open?
3. What is ambient authority, and why does it defeat the harness?
4. Why must task credentials expire?

## Mastery checkpoint

You can write the grant table for any agent you own, defend each cell, and point to the registry line that enforces it.

## References

- [Harness Engineering research base](https://github.com/PacktPublishing/Harness-Engineering-Design-Patterns) - identity and least-privilege patterns, studied via the official public companion repository
- [examples/agent_harness_demo.py](../../examples/agent_harness_demo.py) - the deny-by-default registry, tested

## Previous and next

Previous: [01 Harness vs framework](01-harness-vs-framework.md). Next: [03 Graduated autonomy](03-graduated-autonomy.md).
