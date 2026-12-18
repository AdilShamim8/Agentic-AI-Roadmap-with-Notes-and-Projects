# Project 17 - Asynchronous application agent

Difficulty: ⭐⭐⭐
Estimated time: 1-2 weeks
Status: spec

## Problem

A background-job agent: requests arrive via a queue, long tool calls (simulated slow operations) run asynchronously, progress streams to a status channel, and results are written to a durable store with checkpointed state. The core is the async discipline from [module 03](../../03-agents-in-practice/) plus durable execution from [08/04](../../08-production/04-checkpointing-and-durability.md): a crashed job resumes from its last boundary instead of restarting.

## Requirements

1. An in-process queue with worker tasks (asyncio); jobs carry a task contract.
2. Two simulated slow tools (fetch-with-delay, process) with per-job idempotency keys.
3. Checkpointing after each completed step; a crash-mid-job test that resumes and completes exactly once.
4. Progress events (started, step done, complete) to a status log.
5. Tests: job completes; crash-resume completes exactly once (idempotency); progress events in order; budget (time) exhaustion cancels the job.

## Evaluation

Metrics: throughput of the simulated queue, exactly-once completion rate under injected crashes, resume latency from checkpoint.

## Failure scenarios

Worker dies mid-tool (resume); tool times out (cancellation with the three-class contract); queue backlog (backpressure behavior stated).

## Security

Job credentials are per-task and expire with the job; no ambient authority in workers.

## Extensions

Two queues with different priorities; a dashboard of the status events.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
