# 01 - Diagnostic: where to start

Status: beta | Time: 15 minutes | Scored: placement only, no rubric

Answer without looking anything up. Each answer maps to a starting point; the recommendation at the end is a default, not a verdict.

## Part A - Python comfort

1. What does this print?
```python
def f(items, out=[]):
    out.append(items)
    return out
print(f(1), f(2))
```
2. Write the one-line comprehension that takes a list of dicts and keeps those whose "ok" value is True.
3. What is the difference between `is` and `==`?

## Part B - Engineering basics

4. Your HTTP client call fails once with a 503. What do you add before you retry, and why that and not a bare loop?
5. What does a foreign key buy you that an application-level check does not?
6. Name the one thing a test must never depend on if it wants to run in CI.

## Part C - AI exposure

7. You ask a model a question twice and get two different answers. Name two dials that could explain it.
8. What is a token, roughly, in plain words?
9. A colleague says "the model knows our order system." What is wrong with that sentence?

## Placement

- 0-3 correct overall: start at [01 Foundations](../01-foundations/) with the [from-zero path](../learning-paths/from-zero.md). Take your time with chapters 03-05; they exist for exactly this placement.
- 4-6 correct, weak on Part C: start at [01 Foundations, chapter 01](../01-foundations/01-what-is-agentic-ai.md), skim 03-05, stop skimming at chapter 05.
- Strong on A and B, some C: start at [02 LangGraph core](../02-langgraph-core/); read [01/06, the framework-free agent](../01-foundations/06-minimal-agent-without-a-framework.md), first - it is the fastest orientation there is.
- All nine: [03 Agents in practice](../03-agents-in-practice/) straight away; you already know what a tool call is.

## The one-question self-check

Whatever your placement, if the phrase "the model decides the next step, your code executes it" is already clear, you are ahead of the placement: [03](../03-agents-in-practice/) is safe.

## Answer key

1. `[1] [1, 2]` - the default argument is created once, at function definition.
2. `[d for d in items if d["ok"]]` (or `is True` for strictness).
3. `is` is identity (same object), `==` is equality (same value).
4. Backoff - an immediate bare retry doubles the load on a struggling server and your own latency.
5. The database enforces it under every writer, including future ones; an app check only covers code paths that remember to call it.
6. The network, the clock, or any shared mutable state.
7. Temperature/sampling settings and non-deterministic serving (any of: temperature above zero, different model versions, sampling seeds).
8. The chunk of text the model actually reads - roughly a word or a fraction of one; not a character.
9. Models have no stateful knowledge of your systems; they know what the context contains. Tools and retrieval provide the order system, per call.
