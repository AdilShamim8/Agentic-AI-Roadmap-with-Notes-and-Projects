---
name: research-source-organizer
description: Organizes research sources by topic and argument, producing a structured source log with citations. Use when the user asks to organize, group, classify, or clean up research sources, references, or a reading list. Does not audit datasets - use dataset-quality-auditor for that.
license: MIT
compatibility: Requires Python 3.10+ only when running the optional helper scripts; the organizing procedure itself needs no tools.
metadata:
  author: agentic-ai-roadmap
  version: "1.0.0"
---

# Research source organizer

Organize a pile of research sources into a working source log: grouped by topic, each with a one-line claim it supports, ready to cite.

## Steps

1. Collect the inputs. Ask for the sources if not provided - URLs, titles, PDFs, or notes. If the user has fewer than three sources, say so and stop: organization needs material.
2. Group by topic. Read each source's title and (if available) abstract. Assign one topic per source; when a source serves two topics, assign the primary one and note the secondary.
3. Write the source log, one entry per source, in this order: topic, title, one-line claim this source supports, citation. Build citations in the format defined in [references/citation-formats.md](references/citation-formats.md).
4. Order topics by importance to the user's stated question. If no question was stated, order by recency and say so.
5. Return the log as a Markdown table with columns: Topic, Source, Supports, Citation. Do not editorialize about source quality unless asked.
6. State the gaps: which aspects of the user's question have no source. One sentence each.

## Example

Input: "organize these: attention paper, mcp spec, a blog on evals"
Output:

| Topic | Source | Supports | Citation |
|---|---|---|---|
| Foundations | Attention Is All You Need | Self-attention replaces recurrence | Vaswani et al., 2017 |
| Tooling | MCP specification | A standard protocol for tool access | Anthropic, 2025 |
| Evaluation | Blog: eval-first agents | Regression gates block agent regressions | Smith, 2026 |

Gaps: no source on deployment.

## Edge cases

- A source with no clear topic: assign "Unclassified" and ask the user; do not invent a topic.
- Duplicate sources (same work, two links): keep one, note the duplicate in the log.
- The user asks for opinions on sources: say this skill organizes and cites only, and stop.

## Scope

This skill organizes and formats. It does not evaluate credibility, does not summarize full texts, and does not fetch anything.
