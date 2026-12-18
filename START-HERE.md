# Start here

One page, one question: you know some Python and want to become an engineer who can build agentic AI systems that work in production. Here is exactly how to use this repository.

## What this repository is

A production-grade curriculum: ten modules from LLM fundamentals to production deployment and interview preparation, ten portfolio projects with reference solutions, 37 runnable keyless examples, an eval harness with a CI gate, and a full interview-preparation layer. Everything runs locally without API keys; live models are optional everywhere.

## Prerequisites

- Basic Python: functions, classes, dictionaries, and `pip install`. No machine-learning background required.
- About 2 GB of disk for the environment. No GPU, no paid API, no cloud account.
- Optional: an Anthropic or OpenAI API key if you later want live-model runs. Every exercise has a keyless path.

## Setup (five minutes)

```bash
git clone https://github.com/AdilShamim8/Agentic-AI-Roadmap-with-Notes-and-Projects.git
cd Agentic-AI-Roadmap-with-Notes-and-Projects
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

Verify the install - this runs the whole test suite without any API key:

```bash
pytest -q          # expect: 14+ passed, 2 skipped
python examples/minimal_agent_demo.py   # the framework-free agent loop
```

## The beginner path

Follow [learning-paths/from-zero.md](learning-paths/from-zero.md) as your spine. It sequences the modules in dependency order with weekly time budgets. The short version:

1. [01 Foundations](01-foundations/) - what agents are, LLM fundamentals, prompts, structured outputs, tool calling, and a minimal agent built with no framework at all.
2. [02 LangGraph core](02-langgraph-core/) - state, nodes, edges, reducers, parallel and iterative graphs.
3. [03 Agents in practice](03-agents-in-practice/) - real single-agent systems: persistence, human approval, streaming.
4. [04 Tools and MCP](04-tools-and-mcp/) - tool design and the Model Context Protocol.
5. [05 Agentic patterns](05-agentic-patterns/) - ReAct, planning, supervisors, map-reduce, and when to use none of them.
6. [06 Evals and observability](06-evals-and-observability/) - the module that makes everything else reliable.
7. [07 Multi-agent and A2A](07-multi-agent-and-a2a/), [08 Production](08-production/), [09 Emerging topics](09-emerging-topics/).
8. Advanced tracks: [11 Agent Skills](11-agent-skills/), [12 Harness engineering](12-harness-engineering/), [13 Agent security](13-agent-security/).
9. [10 Interview preparation](10-interview-preparation/) when you are close to interviewing.

## While you learn

- After each chapter, self-check with the matching [quiz](interview/quizzes/) and drill the [question bank](interview/questions/) for that module.
- Build at least three projects from [projects/](projects/) as you go; each has a reference solution to compare against only after you build.
- Take the [diagnostic assessment](assessments/) before module 01 if you are unsure where to start, and the mastery assessments after modules 06 and 08.

## The rules that make this work

1. Run every demo yourself; reading is not learning.
2. Build the project before opening its solution.
3. Trust the evals: when a chapter says a behavior is measured, the measurement exists in this repository.

Questions or stuck? Read [SUPPORT.md](SUPPORT.md). Contributing? Read [CONTRIBUTING.md](CONTRIBUTING.md).
