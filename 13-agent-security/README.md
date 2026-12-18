# 13 - Agent security

Agents read the world and act on it; this module is about everyone who wants that to go wrong. Defensive engineering only: threat models, injection attacks and their structural defenses, poisoned memory, excessive permissions, supply-chain risk through skills and MCP, sandbox boundaries, and incident response - all demonstrated safely with synthetic data and mock services in [examples/agent_security_demo.py](../examples/agent_security_demo.py).

Security here builds on the harness: [module 12](../12-harness-engineering/) is the control plane this module defends.

## What you will learn

- Threat-model an agent system: who attacks, through what surface, for what gain
- Direct and indirect prompt injection, and why structural defenses beat prompts
- Context poisoning and memory poisoning, and the gates that stop them
- Excessive permissions and unauthorized execution
- Data leakage, credential protection, and insecure delegation
- Supply-chain risk: skills, MCP servers, dependencies
- Sandbox boundaries and output validation
- Human oversight as a security control, and incident response for agents

## Chapters

- [01 Threat models](01-threat-models.md) - attacker, surface, gain
- [02 Direct prompt injection](02-direct-prompt-injection.md) - the user is not always friendly
- [03 Indirect injection](03-indirect-injection.md) - the attack arrives in data
- [04 Context poisoning](04-context-poisoning.md) - corrupting what the agent believes
- [05 Memory poisoning](05-memory-poisoning.md) - attacks that outlive the session
- [06 Excessive permissions and unauthorized execution](06-excessive-permissions.md)
- [07 Data leakage and credential protection](07-data-leakage-and-credentials.md)
- [08 Insecure delegation](08-insecure-delegation.md) - who may act for whom
- [09 Supply-chain risk](09-supply-chain.md) - skills, MCP servers, dependencies
- [10 Sandbox boundaries](10-sandbox-boundaries.md) - containing the blast radius
- [11 Output validation](11-output-validation.md) - trusting what leaves the agent
- [12 Human oversight as a control](12-human-oversight.md)
- [13 Incident response for agents](13-incident-response.md)
- [14 Security testing](14-security-testing.md) - the red team you run on yourself

## The runnable layer

- [examples/agent_security_demo.py](../examples/agent_security_demo.py) - safe, synthetic demonstrations: injection canaries, untrusted tool outputs, a poisoned memory write attempt, permission denial - each attack mounted against the module 12 harness and each defense observed working
- Tests in [examples/tests/test_agent_security.py](../examples/tests/test_agent_security.py)

## Ethics and scope

Everything here is defensive. The demonstrations use synthetic data, in-process mock services, and local fixtures - never real targets, real credentials, or third-party systems. If you are testing an agent system, test one you own, with authorization.

## Prerequisites

- [12 Harness engineering](../12-harness-engineering/) - the controls this module attacks and defends
- [04 Tools and MCP](../04-tools-and-mcp/) - the tool surface

## Time

1 to 2 weeks at 2 to 3 hours per day, running each demonstration against the harness as you read.

## What is next

This is the final teaching module. After it: the [interview preparation](../10-interview-preparation/) layer, and the [assessments](../assessments/).
