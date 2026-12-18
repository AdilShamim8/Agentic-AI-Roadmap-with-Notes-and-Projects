# Project 16 - Multi-tool research agent

Difficulty: ⭐⭐⭐
Estimated time: 1-2 weeks
Status: spec (references: [05/02 plan-and-execute](../../05-agentic-patterns/02-plan-and-execute.md), [examples/minimal_agent_demo.py](../../examples/minimal_agent_demo.py))

## Problem

A research agent that decomposes a question, searches two synthetic sources (an internal corpus and a "web" fixture), reads, and synthesizes a cited report - with an iteration budget that ends the loop deterministically and gap-reporting on incomplete findings. The core is budgeted iteration: the [recursion limit as the retrieval cap](../../04-tools-and-mcp/06-retrieval-as-a-tool.md).

## Requirements

1. A planner step that commits sub-questions to state.
2. Two search tools plus a read tool, each with schemas and bounded outputs.
3. A budget field in state, decremented per iteration, checked by the edge - never by the model's judgment.
4. Synthesis with per-claim citations; unresolved sub-questions reported as gaps.
5. Tests: budget exhaustion produces a partial report with gaps named; citation faithfulness on the golden set; loop terminates on every input.

## Evaluation

Golden set: ten questions (six two-source, three single-source, one unanswerable). Metrics: sub-question coverage, citation faithfulness, gap-reporting correctness, iterations per task (should be tight to budget).

## Failure scenarios

A source that returns weak results for one phrasing (reformulation); both sources weak (budget exhaustion path); a source that returns hostile instruction text (tier-4: quoted, never obeyed).

## Security

Sources are tier-4 content; the budget is the anti-loop control; tool outputs bounded (no context flooding).

## Extensions

Parallel sub-questions via Send-style fan-out; a per-source cost tier.

## Solution

Reference patterns: module 05's plan-and-execute chapter and the framework-free loop from project 11.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
