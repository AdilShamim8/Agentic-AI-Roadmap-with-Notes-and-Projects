# A minimal agent without a framework

Module: 01-foundations
Chapter: 06-minimal-agent-without-a-framework
Status: beta
Last reviewed: 2026-11-26
Estimated time: 2 hours

## Learning objectives

- Build a working agent with a while loop, plain Python functions, and model calls - no framework
- Explain every part of the agent execution loop: tools, tool calls, observations, termination
- Know why frameworks exist by feeling the pain points this minimal version hits

## Prerequisites

- [01 What is agentic AI](01-what-is-agentic-ai.md) and [05 Structured outputs and tools](05-structured-outputs-and-tools.md)

## Why this matters

Frameworks are conveniences built on top of a loop you can write yourself. Engineers who only know the framework debug it like a black box; engineers who have built the loop recognize every framework feature as a named, familiar part. This chapter builds that recognition. The approach follows the same instinct as the "build the agent from scratch" arc in Grootendorst and Alammar's An Illustrated Guide to AI Agents (researched via the book's public code repository - the treatment and code here are original).

## The loop, in one diagram

```mermaid
flowchart TD
    U[User input] --> S[Add system prompt and history]
    S --> M[Model call]
    M -- tool call --> T[Execute tool function]
    T --> O[Append observation to history]
    O --> S
    M -- no tool call --> A[Final answer]
    M -- step budget spent --> STOP[Stop: budget cap]
```

That is the entire mechanism. Everything a framework adds - state schemas, checkpointing, human approval, streaming - is a feature bolted onto one of these arrows.

## The four parts you must write

1. Tools as plain functions with self-describing schemas. A tool is a function plus the name, description, and argument schema the model reads to decide to call it. Without the schema, the model cannot use the function; the schema is the interface, not decoration.
2. History as a list of messages. Model output, tool results, everything appends to one list. That list is your state.
3. The loop. Call the model with the history. If the response contains tool calls, execute each, append the results, loop. If it contains no tool calls, it is the answer; stop.
4. A termination guarantee. A step budget - a maximum number of loop iterations enforced by your code, not by the model's judgment. Without it, one confusing tool result can loop forever and bill forever.

## The implementation

The runnable version is [examples/minimal_agent_demo.py](../examples/minimal_agent_demo.py). Its shape, condensed:

```python
@dataclass
class Tool:
    name: str
    description: str
    args: dict          # JSON schema fragment
    func: Callable[..., str]

def run_agent(user_input, tools, model_fn, max_steps=8):
    history = [{"role": "user", "content": user_input}]
    for _ in range(max_steps):          # the termination guarantee
        response = model_fn(history, tools)
        history.append(response)
        calls = response.get("tool_calls", [])
        if not calls:
            return response["content"]   # no tool call: the answer
        for call in calls:
            result = run_tool(tools, call)
            history.append({"role": "tool", "content": result})
    return "Stopped: step budget exhausted."
```

Twenty lines. The demo runs it keyless with a scripted decision layer, then shows the same loop with a live model when an API key is present.

## Common mistakes

- No schema on the tool, then blaming the model for not calling it. The model sees only what the schema and description tell it.
- Termination by politeness ("the prompt says be concise") instead of the budget cap in the code.
- Tool results as Python objects. They must be text (or JSON text) the model can read on the next iteration.
- Catching tool errors and retrying silently in a blanket handler - route the error text to the model and let the loop adapt, or stop the run.

## Failure modes to observe

Run the demo and deliberately break it: make the scripted model always issue another tool call and watch the budget cap stop the run; delete the description from one tool and watch the wrong-tool rate. These two failures - runaway loops and blind tool use - are the two reasons frameworks give you recursion limits and tool schemas as first-class objects.

## Independent exercise

Add a second tool, `calculate(expression)`, and a scripted scenario that needs both tools in sequence. Then add a hard case: a request the tools cannot satisfy. Decide what the agent should do, make it do that, and write one sentence justifying your termination choice.

## Retrieval questions

1. Which four parts must you write yourself in a framework-free agent?
2. Why must the step budget live in code rather than the prompt?
3. What does the model actually receive as a tool result - an object or text?
4. Which arrow in the diagram does a checkpointer attach to, and why?

## Mastery checkpoint

You can rebuild this loop from memory, with the budget, and explain to a non-engineer why the model calls a tool "by itself" (it emits a structured call your code executes - the loop is yours, not the model's).

## References

- [Agent Skills specification](https://agentskills.io/specification.md) - the same minimal-parts philosophy, applied to packaging expertise
- Book 1 in [book-notes](../book-notes/) - the from-scratch treatment this chapter's approach follows

## Previous and next

Previous: [05 Structured outputs and tools](05-structured-outputs-and-tools.md). Next: [02 LangGraph core](../02-langgraph-core/) - the loop you just built, with names, state, and a debugger.
