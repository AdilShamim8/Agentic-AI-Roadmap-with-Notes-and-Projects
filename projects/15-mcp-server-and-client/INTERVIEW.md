# Interview guide - Project 15: MCP server and client

## The pitch

"One inventory MCP server, two consumers with different scopes, contract tests pinning the schema. The reservation tool is idempotent, so a replayed request after a crash cannot double-book. The protocol boundary does the work: the server enforces what the card only advertises."

## Numbers to quote

Authz correctness 100 percent; contract tests fail on any unpinned schema change; zero double-reservations under replay.

## Follow-ups

- "Why MCP over native tools?" The second consumer: one server, two clients - the N-by-M problem the protocol exists to solve.
- "What happens when the server changes?" Contract tests fail the build; breaking changes ship behind a versioned surface.

## Red flags

Post-hoc filtering instead of server-side authorization; clients sharing one credential.
