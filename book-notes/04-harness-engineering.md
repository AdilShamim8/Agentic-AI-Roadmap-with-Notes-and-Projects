# 04 - Harness Engineering

## Bibliography

- Author: Ken Huang
- Publisher: Packt, 2026 (ISBN 978-1-8092-0415-8; title per the official companion repository: Harness Engineering: Design Patterns for Securing Long-Horizon Multi-Agent AI Systems)
- Official page: https://www.oreilly.com/library/view/harness-engineering/9781809204158/
- Official companion repository: https://github.com/PacktPublishing/Harness-Engineering-Design-Patterns

## Verified source access

Official public companion repository: the full pattern list, the harness definition, the package structure, and the author's public article on the paradigm. The book text itself was not accessed; this guide analyzes the public companion material, which is unusually complete (ten chapter patterns, each with a runnable lab).

## Intended audience

Engineers responsible for agent systems that must survive production: the people accountable for what agents with tools and autonomy are allowed to do - and for proving it.

## Why the book is useful

It names and systematizes the layer this curriculum builds in [module 12](../12-harness-engineering/): the control plane - "what agents may know, remember, decide, delegate, execute, observe, resume, and improve," per the companion repository's framing. The ten patterns (control plane, graduated autonomy, identity, intent, context, memory, observability, runtime steering, fleet scalability, data governance) are the same arc as our module's chapters, and the companion's design rule - agent search must stay "bounded, observable, reversible, and evidence-driven" - is the discipline our [budgets](../12-harness-engineering/08-execution-budgets.md), [traces](../12-harness-engineering/11-audit-logging-and-traces.md), and [recovery](../12-harness-engineering/12-checkpointing-recovery-and-compensating-actions.md) chapters enforce.

## Original engineering takeaways (ours)

1. The harness is a boundary object between security and product: the same pattern (a gate, a budget, a trace) is simultaneously a safety control, a compliance artifact, and a feature flag for autonomy. Reading the patterns as three audiences at once is the senior view.
2. The paradigm shift - from deterministic software specified in advance to non-deterministic systems constrained, verified, and steered at runtime - explains why every pattern is a runtime check rather than a build-time guarantee. Our modules teach the same: policy in the harness, never in the prompt.
3. The companion's "both a success path and a bounded unsafe path" lab design is the testing pattern our [security suite](../examples/tests/test_agent_security.py) copies: every defense is proven by mounting the attack.

## Relevant repository lessons

- [Module 12 - Harness engineering](../12-harness-engineering/) - the full curriculum, pattern by pattern
- [The educational harness](../examples/agent_harness_demo.py) - the control plane, runnable and tested
- [13 Agent security](../13-agent-security/) - the adversarial pressure the harness answers
- The owner's [Harness-Engineering repository](https://github.com/AdilShamim8/Harness-Engineering) - advanced material, separate

## Practice suggestions

Before reading: build (or read) our harness demo and run its tests - you will recognize every pattern as something you have already implemented in miniature. While reading: map each book pattern to the harness line that implements it. After: add one control our educational harness deliberately omits - the fleet pattern is the honest gap - and write its test.

## Further reading

- [OWASP agentic security resources](https://genai.owasp.org/) - the threat side of the same coin
- Ken Huang's public article on harness and graph engineering - the paradigm framing in the author's own words

## Attribution

Huang, K. (2026). Harness Engineering: Design Patterns for Securing Long-Horizon Multi-Agent AI Systems. Packt. This guide's analysis is original, based on the book's official public companion repository and the author's public article; the book text was not accessed.
