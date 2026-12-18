# Citation formats

Loaded when a source log needs citations. Two formats are supported; pick per the user's context, defaulting to the compact form.

## Compact form (default)

`Author-Organization, Year` - for informal logs and working notes.

- One or two authors: `Vaswani et al., 2017` (et al. from three authors on).
- Organization as author: `Anthropic, 2025`.
- No date: `n.d.` - never invent one.

## Full form

`Author(s). (Year). Title. Venue or publisher.` - for anything headed toward a document.

- Paper: `Vaswani, A., et al. (2017). Attention Is All You Need. NeurIPS.`
- Specification: `Anthropic. (2025). Model Context Protocol Specification. modelcontextprotocol.io.`
- Blog: `Smith, J. (2026). Eval-first agents. Blog title.`

## Rules that prevent rework

1. Never invent a date, venue, or author. Missing metadata becomes `n.d.` or `[venue unknown]`.
2. One format per document; mixing formats inside one log is a defect.
3. URLs go in the Source column, not the Citation column, unless the user asks for link-style citations.
4. If the user names a style (APA, IEEE), use it and say which; if you are unsure of its exact rules, say so and use the compact form instead of guessing.

## Edge cases

- Two works, same author, same year: append a/b (2026a, 2026b) and keep the assignment consistent in the log.
- The source is a dataset: cite as `Dataset name, Version, Publisher, Year`.
- The user pasted only a URL with no metadata: cite `n.d.` and note `[metadata not extracted]` - do not fabricate the title.
