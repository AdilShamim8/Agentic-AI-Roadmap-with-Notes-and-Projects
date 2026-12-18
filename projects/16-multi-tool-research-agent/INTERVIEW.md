# Interview guide - Project 16: Multi-tool research agent

## The pitch

"Plan-and-execute research over two sources with a budget field that ends the loop deterministically - 'the model decides when to stop' is not a control flow, and my budget test proves the run ends even when the model never wants to. Synthesis cites per claim; unresolved sub-questions surface as named gaps."

## Numbers to quote

Iterations per task vs the budget; citation faithfulness on the golden set; the exhaustion test: partial report with gaps, never an infinite loop.

## Follow-ups

- "Why plan-and-execute over ReAct?" Plan once, execute in parallel; ReAct re-decides per step and serializes.
- "What if the budget exhausts mid-research?" Synthesize on partial findings and mark the gaps - deterministic end, honest output.

## Red flags

Termination by prompt; gap-reporting skipped (silence about missing findings is the dishonest version).
