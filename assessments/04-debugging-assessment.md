# 04 - Debugging assessment

Status: beta | Time: 45 minutes | Rubric-scored: yes (the evaluation-and-debugging dimension is the point)

Three bugs, planted in a working agent. The method in [10/11 Trace debugging round](../10-interview-preparation/11-trace-debugging-round.md) is the intended tool: diagnose from the trace, not from re-reading all the code.

## The setup

Take [`examples/minimal_agent_demo.py`](../examples/minimal_agent_demo.py) (you have read it; it works) and introduce these bugs on purpose - or have someone introduce them for you, unlabeled. Then debug from a clean read of the trace.

## Bug 1 - the silent overwrite

Change `history.append(turn)` to `history[-1] = turn`. Symptom to diagnose: the agent appears to lose its own tool call - the model never sees the observation that would end the loop.

## Bug 2 - the budget that never bites

Change the loop condition `for _ in range(max_steps)` to `while True`. Symptom: with the runaway script (`always_calls_a_tool`), the run does not stop - and nothing in the code can stop it.

## Bug 3 - the tool that lies

In `_get_order_status`, change the unknown-order result to return `"order not found"` (unstructured) instead of the JSON error dict. Symptom: the agent answers "order 99 has shipped" for unknown orders, confidently.

## The protocol

For each bug: run, read the printed trace (add prints if you must - but only at trace level, never inside the functions), write the diagnosis as one sentence ("cause: X, because trace shows Y"), fix, and note what would have caught it in CI (a test name, not a feeling).

## Grader notes

- Full marks: three one-sentence diagnoses naming the mechanism, fixes at the structural level (the while-loop fix restores the budget, not a counter inside), and one test named per bug.
- Partial: bugs found by reading all the code again - found, but the evaluation dimension scores at 8/15; the assessment is of the method, not the answer.
- The security dimension: bug 3 is also a security question - unstructured errors route badly. Note it in your write-up.

## Self-scoring

Before reading the notes: which bug took longest? If it is bug 1, your trace-reading needs practice with the [trace chapter](../10-interview-preparation/11-trace-debugging-round.md); if bug 2, revisit [budgets](../12-harness-engineering/08-execution-budgets.md).
