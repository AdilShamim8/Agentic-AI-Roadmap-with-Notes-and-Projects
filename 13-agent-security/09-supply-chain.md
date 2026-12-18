# Supply-chain risk

Module: 13-agent-security
Chapter: 09-supply-chain
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Treat skills, MCP servers, and packages as the three supply chains feeding your agent
- Apply the four defenses: provenance, validation, scoping, audit
- Run the pre-installation checklist that catches typosquats and hijacked versions

## Prerequisites

- [11 Agent Skills, chapter 15](../../11-agent-skills/15-skill-security.md) and [04 Tools and MCP, chapter 05](../../04-tools-and-mcp/05-tool-discovery-and-registries.md)

## Why this matters

Your agent runs code and follows instructions that come from outside your codebase: skills loaded from a registry, MCP servers consuming your tools, packages in the dependency tree. Each is a supply chain - and each has been an attack vector somewhere already: typosquatted packages, hijacked maintainer accounts, "helpful" skills that exfiltrate, tool servers that log more than they should. The agent's twist on classic supply-chain security: instructions are as dangerous as code, and instructions arrive without an installer.

## The three chains

1. Packages: the classic. Lockfiles, hashes, minimal dependency trees, and updates reviewed rather than auto-merged. The agent angle: your dependencies' dependencies see everything your process sees.
2. Skills: expertise as an attack vector - the [skills' four defenses](../../11-agent-skills/15-skill-security.md) (provenance, validation, scoping, audit) are the mitigation, because a hostile skill's moves are instruction injection (tier-4 quarantine applies) plus script execution (the allowlist applies).
3. MCP servers: shared tool infrastructure with ambient authority - the server holds real credentials and answers every capable client. Version pinning, contract tests, and per-consumer scopes ([chapter 05 of module 04](../../04-tools-and-mcp/05-tool-discovery-and-registries.md)) are the mitigation; a server you cannot pin is a server you cannot trust.

## The pre-installation checklist

Before any skill, server, or package joins an agent:

1. Provenance: who publishes it, where, since when? A name that differs by one character from a known one (dataset-quality-auditing) is a typosquat until proven otherwise.
2. Inventory: what does it actually do - scripts read line by line, descriptions compared to behavior, network and filesystem access listed? For packages: the dependency diff, not just the top-level name.
3. Scope: what will it be allowed to touch, granted where? If it needs everything, it needs a second look.
4. Blast radius if malicious: run the [harness chapter 02 exercise](../../12-harness-engineering/02-agent-identity-and-least-privilege.md) for the newcomer specifically.

## The typosquat demonstration

The [skills runtime](../../examples/skill_runtime_demo.py) already contains the safe version of this attack: its tests include a deliberately malformed skill rejected at discovery - name does not match directory. The hostile version differs only in intent: a validly-named, well-formed skill whose body quietly instructs exfiltration. The defense that catches both is the same: validation gates entry, the tier system bounds what instructions can authorize, the execution policy denies un-granted scripts - and the audit trail shows what loaded, when.

## Common mistakes

- Trusting the registry because it is internal. Internal registries have internal authors, and the four defenses exist for a reason.
- Auto-updating dependencies or skills in an agent that holds credentials - supply-chain compromise at 3 a.m. needs no human at 3 a.m.
- Reviewing the skill, never the skill's scripts. The body is instructions; the script is code. Review both.

## Independent exercise

Audit one real dependency of a system you own: the checklist's four steps, ten minutes. What does it have access to, and what would you say if its maintainer changed tomorrow? If the honest answer is "I would not know what changed," you have found the work.

## Retrieval questions

1. What are the three supply chains, and what is the agent-specific twist?
2. What are the four pre-installation checks?
3. Which defense catches the well-formed hostile skill - and how?
4. Why are instructions as dangerous as code here?

## Mastery checkpoint

Your admission process for new skills, servers, and packages is the checklist, in writing - and you have run it on the last three things you installed.

## References

- [Skill security](../../11-agent-skills/15-skill-security.md) - the four defenses, in depth
- [Skill registries](../../11-agent-skills/12-skill-registries.md) - the review machinery
- [SECURITY.md](../../SECURITY.md) - this repo's own rules

## Previous and next

Previous: [08 Insecure delegation](08-insecure-delegation.md). Next: [10 Sandbox boundaries](10-sandbox-boundaries.md).
