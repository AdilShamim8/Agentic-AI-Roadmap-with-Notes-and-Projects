"""A minimal agent without a framework: the loop, built from scratch.

The agent loop here is real: tools as plain functions with JSON-schema
fragments, history as a list of messages, and a step budget that
terminates the run in code. The model decision layer is a scripted
stand-in so the demo runs without API keys (build_live_agent() shows
the same loop with a real model when a key is present).

Run:
    python examples/minimal_agent_demo.py

Environment:
    none required for the scripted run. ANTHROPIC_API_KEY is only needed
    to build the live agent; importing this module never needs a key.
"""

from __future__ import annotations

import json
import os
from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from dotenv import load_dotenv

if TYPE_CHECKING:
    from langchain_anthropic import ChatAnthropic

load_dotenv()

Response = dict[str, Any]  # a model turn: {"content", "tool_calls"?}


@dataclass(frozen=True)
class Tool:
    """A function plus the self-description a model needs to call it."""

    name: str
    description: str
    args: dict[str, str]  # argument name -> type description
    func: Callable[..., str]


# --- Synthetic order corpus (like every keyless demo in this repo) -------

_ORDERS: dict[str, dict[str, str]] = {
    "42": {"status": "shipped", "eta": "Friday", "tier": "standard"},
    "77": {"status": "processing", "eta": "unknown", "tier": "loyalty"},
}

_POLICY = (
    "Standard tier: refunds within 30 days, to the original payment "
    "method. Loyalty tier: cancel within 90 days for a 10 percent "
    "credit on every cancelled order."
)


def _get_order_status(order_id: str) -> str:
    order = _ORDERS.get(order_id)
    if order is None:
        return json.dumps({"error": "unknown order", "order_id": order_id})
    return json.dumps({"order_id": order_id, **order})


def _refund_policy() -> str:
    return _POLICY


TOOLS: list[Tool] = [
    Tool(
        name="get_order_status",
        description=(
            "Returns status and eta for one order. Use when the user asks "
            "where an order is or when it arrives. Does not return refund "
            "terms - call refund_policy for that."
        ),
        args={"order_id": "string, the order number"},
        func=_get_order_status,
    ),
    Tool(
        name="refund_policy",
        description=(
            "Returns the refund and cancellation policy by tier. Use when "
            "the user asks about refunds, returns, or cancellation terms."
        ),
        args={},
        func=_refund_policy,
    ),
]


def run_tool(tools: list[Tool], name: str, args: dict[str, Any]) -> str:
    """Execute one tool call with validation; errors return as text."""
    tool = next((t for t in tools if t.name == name), None)
    if tool is None:
        known = ", ".join(t.name for t in tools)
        return f"Error: unknown tool '{name}'. Known tools: {known}."
    unknown = set(args) - set(tool.args)
    if unknown:
        return (
            f"Error: '{name}' does not accept {sorted(unknown)}. "
            f"Accepted: {sorted(tool.args)}."
        )
    try:
        return tool.func(**args)
    except Exception as exc:  # noqa: BLE001 - the model sees the text
        return f"Error while running '{name}': {exc}"


def run_agent(
    user_input: str,
    tools: list[Tool],
    model_fn: Callable[[list[dict[str, Any]], list[Tool]], Response],
    max_steps: int = 8,
) -> tuple[str, list[dict[str, Any]]]:
    """The whole framework-free loop. Returns (answer, history)."""
    history: list[dict[str, Any]] = [{"role": "user", "content": user_input}]
    for _ in range(max_steps):  # the termination guarantee, in code
        response = model_fn(history, tools)
        turn: dict[str, Any] = {"role": "assistant", **response}
        history.append(turn)
        calls = turn.get("tool_calls", [])
        if not calls:
            return str(turn.get("content", "")), history
        for call in calls:
            result = run_tool(tools, call["name"], call["args"])
            history.append({"role": "tool", "name": call["name"], "content": result})
    return "Stopped: step budget exhausted.", history


class ScriptedModel:
    """Deterministic stand-in for a model: replays a fixed decision list."""

    def __init__(self, turns: list[Response]) -> None:
        self._turns = list(turns)
        self._i = 0

    def __call__(
        self, history: list[dict[str, Any]], tools: list[Tool]
    ) -> Response:
        if self._i >= len(self._turns):
            return {"content": "(scripted turns exhausted; answering.)"}
        turn = self._turns[self._i]
        self._i += 1
        return turn


def always_calls_a_tool(
    history: list[dict[str, Any]], tools: list[Tool]
) -> Response:
    """A broken 'model': never stops requesting tools. Budget bait."""
    return {"tool_calls": [{"name": tools[0].name, "args": {"order_id": "42"}}]}


def build_live_agent() -> Callable[[str], str]:
    """Same loop with a real model. Requires ANTHROPIC_API_KEY."""
    from langchain_anthropic import ChatAnthropic

    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise RuntimeError("ANTHROPIC_API_KEY not set")
    client = ChatAnthropic(model="claude-sonnet-5-5")

    def ask(user_input: str) -> str:
        answer, _ = run_agent(user_input, TOOLS, _langchain_model(client))
        return answer

    return ask


def _langchain_model(client: ChatAnthropic) -> Callable[
    [list[dict[str, Any]], list[Tool]], Response
]:
    """Adapt a LangChain chat model to the loop's model_fn contract."""

    def model_fn(history: list[dict[str, Any]], tools: list[Tool]) -> Response:
        schemas = [
            {"name": t.name, "description": t.description, "args": t.args}
            for t in tools
        ]
        system = (
            "You are a support agent. Answer using the tools when they "
            f"help. Tools: {json.dumps(schemas)}"
        )
        text = client.invoke([("system", system), *history]).content
        return {"content": str(text)}

    return model_fn


def main() -> None:
    print("=== Minimal agent, framework-free ===\n")

    print("--- Run 1: one tool call, then the answer ---")
    script = ScriptedModel([
        {"tool_calls": [{"name": "get_order_status", "args": {"order_id": "42"}}]},
        {"content": "Order 42 has shipped and should arrive Friday."},
    ])
    answer, history = run_agent(
        "Where is order 42?", TOOLS, script, max_steps=4
    )
    for msg in history:
        if msg["role"] == "assistant" and msg.get("tool_calls"):
            names = ", ".join(c["name"] for c in msg["tool_calls"])
            print(f"  [assistant] calls: {names}")
        else:
            print(f"  [{msg['role']}] {str(msg.get('content'))[:70]}")
    print(f"  ANSWER: {answer}\n")

    print("--- Run 2: the budget cap stops a runaway loop ---")
    answer, history = run_agent(
        "Never answer, keep calling tools.", TOOLS, always_calls_a_tool,
        max_steps=3,
    )
    print(f"  steps in history: {len(history)}")
    print(f"  ANSWER: {answer}\n")

    print("--- Run 3: tool errors route to the model as text ---")
    print(" ", run_tool(TOOLS, "delete_order", {"order_id": "42"}))
    print(" ", run_tool(TOOLS, "get_order_status", {"customer": "me"}))


if __name__ == "__main__":
    main()
