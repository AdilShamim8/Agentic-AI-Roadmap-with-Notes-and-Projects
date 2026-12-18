# 05 - Book-to-curriculum map

Where each book's territory lives in this repository. Use it in either direction: after a book chapter, land on the runnable lesson that covers the same ground; before a module, see which reading deepens it.

| Book | Territory | Repository lesson | The runnable artifact |
|---|---|---|---|
| 01 Illustrated Guide | Agent anatomy, chains vs agents | [01/01 What is agentic AI](../01-foundations/01-what-is-agentic-ai.md) | - |
| 01 Illustrated Guide | LLM fundamentals, tokens, context | [01/03 LLM fundamentals](../01-foundations/03-llm-fundamentals.md) | - |
| 01 Illustrated Guide | Tool use | [01/05 Structured outputs and tools](../01-foundations/05-structured-outputs-and-tools.md) | - |
| 01 Illustrated Guide | From-scratch agent (TinyAgent) | [01/06 Minimal agent, no framework](../01-foundations/06-minimal-agent-without-a-framework.md) | [minimal_agent_demo.py](../examples/minimal_agent_demo.py) |
| 01 Illustrated Guide | Memory | [03/02 Persistence and memory](../03-agents-in-practice/02-persistence-and-memory.md) | - |
| 01 Illustrated Guide | Planning | [05/02 Plan and execute](../05-agentic-patterns/02-plan-and-execute.md) | plan_execute demo |
| 01 Illustrated Guide | Evaluation | [Module 06](../06-evals-and-observability/) | [run_evals.py](../examples/run_evals.py) |
| 01 Illustrated Guide | Multi-agent collaboration | [Module 07](../07-multi-agent-and-a2a/) | a2a demos |
| 01 Illustrated Guide | Multimodal, coding agents | [09 emerging topics](../09-emerging-topics/) | project 06, project 04 |
| 02 Building Applications | Application architecture | [Module 03](../03-agents-in-practice/), [08/02](../08-production/02-docker-deployment.md) | - |
| 02 Building Applications | Design trade-offs, single vs multi | [05/08 When to use which](../05-agentic-patterns/08-when-to-use-which.md) | - |
| 02 Building Applications | Deployment, reliability | [Module 08](../08-production/) | k8s manifests |
| 03 Agent Skills | Skills fundamentals, packaging | [11/01-03](../11-agent-skills/01-skills-vs-tools-prompts-workflows.md) | [skills/](../skills/) |
| 03 Agent Skills | Skill design, task structuring | [11/04 Instructions](../11-agent-skills/04-writing-skill-instructions.md) | skills |
| 03 Agent Skills | Skill selection, activation | [11/06-08](../11-agent-skills/06-skill-discovery.md) | [skill_runtime_demo.py](../examples/skill_runtime_demo.py) |
| 03 Agent Skills | Skill evaluation, security | [11/14-15](../11-agent-skills/14-skill-evaluation.md) | [test_skill_runtime.py](../examples/tests/test_skill_runtime.py) |
| 04 Harness Engineering | Harness vs framework, control plane | [12/01](../12-harness-engineering/01-harness-vs-framework.md) | - |
| 04 Harness Engineering | Identity, least privilege | [12/02](../12-harness-engineering/02-agent-identity-and-least-privilege.md) | [agent_harness_demo.py](../examples/agent_harness_demo.py) |
| 04 Harness Engineering | Graduated autonomy, approval gates | [12/03](../12-harness-engineering/03-graduated-autonomy.md), [12/05](../12-harness-engineering/05-approval-gates.md) | agent_harness_demo.py |
| 04 Harness Engineering | Context trust, memory governance | [12/06-07](../12-harness-engineering/06-context-trust-and-provenance.md) | - |
| 04 Harness Engineering | Budgets, steering, recovery | [12/08, 10, 12](../12-harness-engineering/08-execution-budgets.md) | agent_harness_demo.py |
| 04 Harness Engineering | Fleets, data governance | [12/13-14](../12-harness-engineering/13-failure-isolation-and-fleets.md) | - |
| OWASP agentic security | Injection, poisoning, permissions | [13/02-06](../13-agent-security/02-direct-prompt-injection.md) | [agent_security_demo.py](../examples/agent_security_demo.py) |
| OWASP agentic security | Supply chain, sandboxes, testing | [13/09-14](../13-agent-security/09-supply-chain.md) | [test_agent_security.py](../examples/tests/test_agent_security.py) |

## Reading orders

- Beginner: book 01 alongside modules 01-03; the others later - module 11 and 12 assume production context.
- Intermediate (shipping soon): book 02 with module 08; book 04 with module 12; book 03 when you feel your prompts repeating themselves.
- Security-focused: book 04 then module 13, with the OWASP resources as the primary sources throughout.
