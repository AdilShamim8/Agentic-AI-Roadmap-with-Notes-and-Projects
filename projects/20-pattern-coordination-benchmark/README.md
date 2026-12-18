# Project 20 - Pattern coordination benchmark

Difficulty: ⭐⭐⭐⭐
Estimated time: 2 weeks
Status: spec

## Problem

Build the shared benchmark the [patterns module](../../05-agentic-patterns/) asks for: run four patterns - single ReAct-style agent, supervisor with specialists, plan-and-execute, and map-reduce - over identical tasks, with identical tools and a shared golden set, and measure what actually differs: steps, tokens, wall time, and task success. Never invent numbers: every result printed comes from a run.

## Requirements

1. Four pattern implementations over the same tool set and synthetic domain (keyless, scripted decisions).
2. A shared task suite: at least fifteen tasks across three difficulty classes.
3. Measurement per run: steps, estimated tokens, logical time, success/failure, and coordination overhead (steps spent not doing task work).
4. A results table generator (Markdown output) and a recorded baseline in the repo.
5. Tests: each pattern terminates on every task within its budget; the benchmark is deterministic (seeded).

## Evaluation

The benchmark IS the evaluation: per-pattern scores across the task classes, honestly reported, with the trade-off narrative the numbers support - and explicit notes on what the benchmark cannot measure (quality of open-ended output, for example).

## Failure scenarios

A task that punishes parallelism (map-reduce overhead with no payoff); a task that punishes serial re-deciding (ReAct step count); ties where the theory says ties.

## Security

Keyless, synthetic, read-only tools - the benchmark measures coordination, not damage; the usual tier discipline applies to task inputs.

## Extensions

Add a fifth pattern (hierarchical) and the cost of the extra layer; re-run after any tool change to catch drift.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
