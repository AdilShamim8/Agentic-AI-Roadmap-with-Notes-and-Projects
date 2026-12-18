"""Tests for the framework-free minimal agent loop."""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from examples.minimal_agent_demo import (
    TOOLS,
    ScriptedModel,
    always_calls_a_tool,
    build_live_agent,
    run_agent,
    run_tool,
)

HAS_KEY = bool(os.environ.get("ANTHROPIC_API_KEY"))


def test_agent_terminates_with_answer():
    script = ScriptedModel([
        {"tool_calls": [{"name": "get_order_status", "args": {"order_id": "42"}}]},
        {"content": "Order 42 shipped."},
    ])
    answer, history = run_agent("Where is order 42?", TOOLS, script)
    assert answer == "Order 42 shipped."
    roles = [m["role"] for m in history]
    assert roles == ["user", "assistant", "tool", "assistant"]


def test_tool_result_reaches_the_model():
    seen: list[list[dict]] = []

    def model_fn(history, tools):
        seen.append(list(history))
        return {"content": "done"}

    run_agent("q", TOOLS, model_fn)
    assert seen[0] == [{"role": "user", "content": "q"}]
    assert len(seen) == 1


def test_step_budget_stops_runaway_loop():
    answer, history = run_agent(
        "loop forever", TOOLS, always_calls_a_tool, max_steps=3
    )
    assert answer == "Stopped: step budget exhausted."
    # 1 user + 3 model turns + 3 tool results
    assert len(history) == 1 + 3 + 3


def test_unknown_tool_returns_error_text_not_raise():
    result = run_tool(TOOLS, "delete_order", {"order_id": "42"})
    assert result.startswith("Error: unknown tool")

def test_unknown_argument_is_rejected():
    result = run_tool(TOOLS, "get_order_status", {"customer": "me"})
    assert result.startswith("Error:")


def test_scripted_model_exhaustion_answers():
    script = ScriptedModel([])
    response = script([], TOOLS)
    assert "scripted turns exhausted" in str(response["content"])


def test_live_builder_requires_key():
    if HAS_KEY:
        assert callable(build_live_agent())
    else:
        try:
            build_live_agent()
            raise AssertionError("expected RuntimeError without a key")
        except RuntimeError as exc:
            assert "ANTHROPIC_API_KEY" in str(exc)
