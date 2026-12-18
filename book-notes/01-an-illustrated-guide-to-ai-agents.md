# 01 - An Illustrated Guide to AI Agents

## Bibliography

- Authors: Maarten Grootendorst and Jay Alammar
- Publisher: O'Reilly Media, 2026 (ISBN 979-8-3416-6269-8 per the book's official repository)
- Official page: https://www.oreilly.com/library/view/an-illustrated-guide/9798341662681/
- Official code repository: https://github.com/HandsOnLLM/An-Illustrated-Guide-To-AI-Agents

## Verified source access

Public author resources: the book's official code repository (full chapter structure, approach, and reviews) and public publisher listings. The book text itself was not accessed; this guide analyzes only the public material.

## Intended audience

Engineers new to agents who want the full stack - from tokenization to multi-agent systems - assembled one component at a time, visually.

## Why the book is useful

It builds an agent ("TinyAgent") entirely from scratch, using nothing but LLM calls - the same instinct this curriculum applies in [01 Foundations, chapter 06](../01-foundations/06-minimal-agent-without-a-framework.md). When you have assembled the loop yourself, every framework feature becomes a named, familiar part instead of magic. The book's 300-plus original figures make it the best-known visual treatment of the field's fundamentals.

## High-level structure (from the official repository)

Ten chapters: introduction to agents; large language models; reasoning LLMs; memory; tools; planning; evaluation; multi-agent collaboration; multimodal understanding; coding agents. Each chapter adds one component to the from-scratch agent.

## Original engineering takeaways (ours, not the book's)

1. Build order matters: LLM mechanics before reasoning models, tools before planning - each component is only meaningful once you have felt the previous component's limits.
2. The from-scratch agent is a diagnostic instrument, not a production pattern: you build it once to understand what frameworks automate, then you use a framework.
3. Evaluation appears as a first-class chapter - not an appendix - which matches this curriculum's eval-first stance exactly.

## Relevant repository lessons

- [A minimal agent without a framework](../01-foundations/06-minimal-agent-without-a-framework.md) and [`minimal_agent_demo.py`](../examples/minimal_agent_demo.py) - our from-scratch loop
- [LLM fundamentals](../01-foundations/03-llm-fundamentals.md) - tokens, context, model selection
- [Agentic patterns](../05-agentic-patterns/) - the named versions of the book's planning and collaboration chapters
- [09 Emerging topics](../09-emerging-topics/) - multimodal and coding agents

## Practice suggestions

Before reading: build the from-scratch agent from chapter 06 of module 01. While reading: after each book chapter, name which part of your minimal agent it upgrades - memory, tools, planning - and add the smallest version of it. After: rebuild the loop from memory with a budget cap, then open [02 LangGraph core](../02-langgraph-core/) and recognize every feature.

## Further reading

- The book's repository (free, runnable notebooks for each chapter)
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) - the paper behind the transformer chapters

## Attribution

Grootendorst, M., and Alammar, J. (2026). An Illustrated Guide to AI Agents. O'Reilly Media. This guide's analysis is original, based on the book's public repository and publisher listings; quoted facts are limited to public bibliographic and structural information.
