# 08 - Remediation

Status: beta | When: after any assessment that scores below 80 or triggers a cap

Remediation is not failure processing; it is the shortest path from a specific gap to a specific lesson. Every low-scoring dimension maps to a defined path below. Do the path, then retake the assessment - a remediation without a retake is a note, not a fix.

## By dimension

### Conceptual understanding below 20 (of 25)

The mechanism is not yet yours in your own words. Reread the module's chapter that the assessment named, then do the retrieval questions at its end without looking. Then teach the concept aloud to an empty room for three minutes - the stumble points are the remaining gaps. Re-quiz with the [module quiz](../interview/quizzes/) same day, and the [question bank](../interview/questions/) two days later (spaced).

### Implementation correctness below 24 (of 30)

The edges got you. Take the failing submission, write the list of named edge cases it mishandled, and for each: one test, red; the fix; green. Do not rewrite - patch against tests. The discipline being remediated is "edges are first-class," and the test-first order is what installs it.

### Architecture decisions below 12 (of 15)

The "why" was missing. Redo only the decision table: choice, constraint that forces it, one rejected alternative. One page for the assessment's system. Then read [the when-to-use-which chapter](../05-agentic-patterns/08-when-to-use-which.md) and check your table against its questions - each row of yours that cannot survive its questions gets rewritten.

### Evaluation and debugging below 12 (of 15)

You shipped unmeasured or debugged by archaeology. Build the smallest golden set: five rows, one evaluator, one printed score - for the system the assessment used. Then plant one bug (the [debugging assessment's](04-debugging-assessment.md) bugs are fine) and find it from the trace only. Measurement and trace-reading are the two muscles; each gets one exercise.

### Security and reliability below 12 (of 15), or a cap triggered

The most serious remediation - a capped assessment means a specific failure, not a general weakness. Find the cap's trigger: the un-gated destructive action, the trusted retrieved text, the secret in the log, the unbounded loop. Fix that one thing structurally, write the test that proves it, then read the [module 13 chapter](../13-agent-security/) that owns the failure class. Then - and only then - the retake.

## Spaced review

The [master task's learning science](../START-HERE.md): revisit the remediated dimension's material at roughly day 1, day 3, day 7, and day 14 - the module quiz on day 1, the question bank on day 3, teach-aloud on day 7, and on day 14 retake the original assessment cold. The day-14 retake is the real score; everything before it was practice.

## When remediation does not work

If the same dimension scores low twice, the gap is upstream: go one module back and take that module's quiz. Agentic systems are stacked - a LangGraph-core gap surfaces as an agents-in-practice failure. The quiz ladder finds the real floor, and the floor is where remediation starts.
