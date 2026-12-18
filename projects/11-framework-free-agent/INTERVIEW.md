# Interview guide - Project 11: Framework-free agent

Status: beta | Related: [project README](README.md), [project stories](../../10-interview-preparation/15-project-stories.md)

## The pitch

"I built the agent loop from scratch - no framework: tools as functions with schemas, history as a list, a step budget in code, and structured error routing. Twenty lines of loop taught me more about what LangGraph actually does than any tutorial - and when my budget test proves a runaway model cannot bill forever, that is engineering, not vibes."

## The whiteboard script

Draw the loop: model call, tool-call check, execution, observation, budget. Then annotate the three decisions: errors as model-visible text (routing, not exception), budget in code (never the model's judgment), trace per step (debuggability is a design decision at this level).

## The numbers you quote

- Steps per task on your golden set (tight - 2-3 for two-tool requests).
- Budget-exhaustion test: exactly 1 user turn + N model turns + N tool results.
- Zero budget exhaustions on answerable requests.

## The follow-ups

- "Why not use a framework?" Wrong question to resist - answer the real one: this is a teaching artifact that makes every framework feature legible; in production you would use LangGraph and know exactly what each feature wraps.
- "What breaks first without the budget?" A model that always issues another tool call on a confusing result - describe the loop and the bill.
- "Why structured errors instead of exceptions?" The model routes on the difference between unknown order and backend down; an exception hides that distinction from the only component that can adapt.

## The red flags

- Presenting it as production-ready (it is a foundation, and the honest framing is the senior signal).
- No budget test in the submission - the project's whole point.
- Tools throwing exceptions "handled by the framework" - there is no framework here.
