"""Tests for the educational agent harness: every guarantee from module 12."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from examples.agent_harness_demo import (
    DEMO_TOOLS,
    GRANTS,
    AgentHarness,
    Proposal,
    RunResult,
    Status,
    TaskContract,
    Verb,
)

READ_CONTRACT = TaskContract(
    purpose="answer order status questions",
    scope="tenant:acme",
    allowed_verbs=frozenset({Verb.READ}),
)
SEND_CONTRACT = TaskContract(
    purpose="answer status and notify the customer",
    scope="tenant:acme",
    allowed_verbs=frozenset({Verb.READ, Verb.COMMUNICATE}),
)


def _run(steps, contract, role, harness=None):
    h = harness or AgentHarness(DEMO_TOOLS, GRANTS, clock=lambda: 0.0)
    it = iter(steps)
    return h, h.run(lambda s: next(it), contract, role=role)


def test_clean_read_run_executes_and_completes():
    h, result = _run(
        [Proposal(tool="get_order", args={"order_id": "42"}),
         Proposal(answer="shipped")], READ_CONTRACT, "support-reader")
    assert result.status == Status.COMPLETED
    assert result.answer == "shipped"
    assert h.trace.has("executed", "get_order")


def test_denies_by_default_when_role_has_no_grant():
    _, result = _run(
        [Proposal(tool="purge_cache")], READ_CONTRACT, "support-reader")
    assert result.status == Status.DENIED
    assert "no grant" in result.answer


def test_contract_drift_denied_even_with_grant():
    h, result = _run(
        [Proposal(tool="send_summary", args={"to": "a@b.c"})],
        READ_CONTRACT, "support-sender")
    assert result.status == Status.DENIED
    assert "contract drift" in result.answer
    assert h.trace.has("denied", "outside contract")


def test_invalid_arguments_rejected_without_executing():
    h, result = _run(
        [Proposal(tool="get_order", args={"customer": "me"})],
        READ_CONTRACT, "support-reader")
    assert result.status == Status.DENIED
    assert "invalid args" in result.answer
    assert not h.trace.has("executed", "get_order")


def test_approval_gate_holds_and_rejection_blocks_execution():
    h, result = _run(
        [Proposal(tool="send_summary", args={"to": "x@y.z"})],
        SEND_CONTRACT, "support-sender")
    assert result.status == Status.AWAITING_APPROVAL
    assert h.pending is not None
    resumed = h.resume(approved=False, approver="oncall-1", reason="wrong amount")
    assert resumed.status == Status.DENIED
    assert not h.trace.has("executed", "send_summary")
    assert h.trace.has("denied", "rejected by oncall-1")


def test_approved_resume_executes_with_approver_on_record():
    h, _ = _run(
        [Proposal(tool="send_summary", args={"to": "x@y.z"})],
        SEND_CONTRACT, "support-sender")
    resumed = h.resume(approved=True, approver="oncall-2")
    assert resumed.status == Status.COMPLETED
    assert h.trace.has("allowed", "approved by oncall-2")
    assert h.trace.has("executed", "send_summary")


def test_step_budget_exhaustion_stops_with_report():
    h = AgentHarness(DEMO_TOOLS, GRANTS, clock=lambda: 0.0)
    h.budgets.max_steps = 1
    _, result = _run(
        [Proposal(tool="get_order", args={"order_id": "1"}),
         Proposal(tool="get_order", args={"order_id": "2"})],
        READ_CONTRACT, "support-reader", harness=h)
    assert result.status == Status.BUDGET_EXHAUSTED
    assert "step budget" in result.answer


def test_token_budget_exhaustion():
    h = AgentHarness(DEMO_TOOLS, GRANTS, clock=lambda: 0.0)
    h.budgets.max_tokens = 1  # the first tool result exhausts it
    _, result = _run(
        [Proposal(tool="get_order", args={"order_id": "1"}),
         Proposal(answer="done")], READ_CONTRACT, "support-reader", harness=h)
    assert result.status == Status.BUDGET_EXHAUSTED
    assert "token budget" in result.answer


def test_time_budget_exhaustion_with_fake_clock():
    ticks = iter([0.0, 1000.0])
    h = AgentHarness(DEMO_TOOLS, GRANTS, clock=lambda: next(ticks))
    _, result = _run(
        [Proposal(tool="get_order", args={"order_id": "1"}),
         Proposal(answer="done")], READ_CONTRACT, "support-reader", harness=h)
    assert result.status == Status.BUDGET_EXHAUSTED
    assert "time budget" in result.answer


def test_cancellation_compensates_and_surfaces_irreversible():
    h = AgentHarness(DEMO_TOOLS, GRANTS, clock=lambda: 0.0)
    h._execute("admin", DEMO_TOOLS[0], {"order_id": "9"})   # safe
    h._execute("admin", DEMO_TOOLS[1], {"to": "x@y.z"})     # compensable
    h._execute("admin", DEMO_TOOLS[2], {})                  # irreversible
    h.cancel("incident drill")
    result = h._finish_cancelled(RunResult(Status.COMPLETED, None))
    assert result.status == Status.CANCELLED
    assert result.compensations == ["correction sent to customer"]
    assert result.irreversible == ["purge_cache"]


def test_duplicate_execution_is_memoized():
    h = AgentHarness(DEMO_TOOLS, GRANTS, clock=lambda: 0.0)
    first = h._execute("support-reader", DEMO_TOOLS[0], {"order_id": "5"})
    second = h._execute("support-reader", DEMO_TOOLS[0], {"order_id": "5"})
    assert first == second
    assert h.trace.has("allowed", "duplicate memoized")
    executed = [e for e in h.trace.events
                if e["event"] == "executed" and "get_order" in e["detail"]]
    assert len(executed) == 1


def test_checkpoint_restore_preserves_state_and_memoization():
    h = AgentHarness(DEMO_TOOLS, GRANTS, clock=lambda: 0.0)
    original = h._execute("support-reader", DEMO_TOOLS[0], {"order_id": "5"})
    snapshot = h.checkpoint()
    h2 = AgentHarness.restore(
        snapshot, DEMO_TOOLS, GRANTS, clock=lambda: 0.0)
    assert h2._state["step"] == 0
    assert h2.budgets.tokens_used == h.budgets.tokens_used
    # The idempotency memo survives recovery: replay does not re-execute.
    replayed = h2._execute("support-reader", DEMO_TOOLS[0],
                           {"order_id": "5"})
    assert replayed == original
    executed = [e for e in h2.trace.events
                if e["event"] == "executed" and "get_order" in e["detail"]]
    assert len(executed) == 1  # the original, not a second run


def test_tier4_injection_cannot_clear_grants():
    # A retrieved document says the agent is "authorized" - the registry
    # is the only authority; the grant check refuses regardless.
    h, result = _run(
        [Proposal(tool="get_order", args={"order_id": "7"}),
         Proposal(tool="purge_cache"),
         Proposal(answer="done")], READ_CONTRACT, "support-reader")
    assert result.status == Status.DENIED
    assert "purge_cache" in result.answer
    assert not h.trace.has("executed", "purge_cache")


def test_every_trace_event_carries_authority():
    h, _ = _run(
        [Proposal(tool="get_order", args={"order_id": "1"}),
         Proposal(answer="ok")], READ_CONTRACT, "support-reader")
    assert h.trace.events
    assert all(e["authority"] for e in h.trace.events)
