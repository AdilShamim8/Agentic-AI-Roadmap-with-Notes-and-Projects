# Threat models

Module: 13-agent-security
Chapter: 01-threat-models
Status: beta
Last reviewed: 2026-11-26
Estimated time: 45 minutes

## Learning objectives

- Build a threat model for an agent: attacker, surface, gain
- Enumerate the surfaces unique to agents, beyond web-app threat models
- Rank defenses by which surface they close

## Prerequisites

- [12 Harness engineering](../../12-harness-engineering/), at minimum [chapter 01](../../12-harness-engineering/01-harness-vs-framework.md)

## Why this matters

An agent system has every attack surface of the software it replaces - plus surfaces classical threat models do not have: the agent reads untrusted text and treats it as input to a reasoner that controls actions. Threat modeling is how security work escapes the checklist trap: for each attacker, surface, and gain, either a structural defense exists or you have found your next security task.

## The model, in one table

| Attacker | Surface | Gain |
|---|---|---|
| Hostile user | their own inputs | unauthorized actions, data beyond their scope |
| Hostile content author | retrieved docs, web pages, messages, tool results | the agent executes the attacker's instructions |
| Compromised dependency | skills, MCP servers, packages | code execution, ambient authority |
| Curious insider | traces, logs, memory stores | data aggregation beyond any one user's view |
| A2A peer | task payloads, agent cards | privilege via delegation |

The classical surfaces (network, auth, storage) still exist underneath - the agent-specific question is always the same: what converts untrusted text into agent action, or untrusted data into stored belief?

## The unique agent surfaces

```mermaid
flowchart TD
    U[User input] --> M[Model]
    R[Retrieved content] --> M
    T[Tool results] --> M
    A[A2A messages] --> M
    M --> ACT[Tool calls with authority]
    M --> W[Memory writes that outlive the run]
    M --> O[Outputs users or systems trust]
    R -.injection.-> ACT
    T -.poisoned result.-> W
    A -.delegation abuse.-> ACT
```

1. Instruction channels: anything the model reads can carry instructions - the user's message (legitimate), retrieved documents (tier 4 per [context trust](../../12-harness-engineering/06-context-trust-and-provenance.md)).
2. Authority channels: the tools the agent can call, the credentials it holds - the [registry](../../12-harness-engineering/02-agent-identity-and-least-privilege.md).
3. Belief channels: memory writes that steer future runs - the [memory gate](../../12-harness-engineering/07-memory-governance.md).
4. Trust channels: outputs that downstream systems or humans act on without re-checking.

## Ranking the defenses

The harness chapters built the defenses; the threat model tells you which to deploy where:

- Against hostile users: contracts and drift detection (their request may be legitimate, their goals may not be).
- Against hostile content: tier-4 quarantine - quoted, never obeyed - plus structural grants that no instruction in any document can clear.
- Against compromised dependencies: provenance, validation, scoped execution - skills' [four defenses](../../11-agent-skills/15-skill-security.md).
- Against insiders: redaction at write time, subject-keyed namespaces, erasure.
- Against A2A peers: per-caller authorization at the server, delegation chains with bounded authority.

The pattern across all five: text never grants authority; only the harness's records do. That single sentence is the agent-security thesis.

## Common mistakes

- Porting the web-app checklist (XSS, SQLi) and stopping. Necessary, not sufficient - the model is a new execution surface.
- Threat modeling the model, not the system. "Can the prompt be jailbroken" matters less than "what can a jailbroken prompt actually do" - which the registry answers.
- No attacker for the data aggregation path: each individual access is legitimate; the attack is the union.

## Independent exercise

Threat-model the last agent you shipped with the table: five attackers, their surfaces, their gains. For each gain, name the structural defense or write "gap" - every gap is a work item, and the ones with a hostile-content author and no tier discipline are the urgent ones.

## Retrieval questions

1. What are the five attacker-surface-gain rows?
2. What are the four unique agent channels?
3. What is the agent-security thesis, in one sentence?
4. Why is the data-aggregation attack invisible to per-request authorization?

## Mastery checkpoint

You can fill the table for any agent system from memory, and for each gain either name the deployed defense or the ticket that will become one.

## References

- OWASP agentic security resources - the industry baseline this module extends
- [Harness engineering](../../12-harness-engineering/) - the control plane every defense lives in

## Previous and next

Previous: [12 Harness engineering](../../12-harness-engineering/). Next: [02 Direct prompt injection](02-direct-prompt-injection.md).
