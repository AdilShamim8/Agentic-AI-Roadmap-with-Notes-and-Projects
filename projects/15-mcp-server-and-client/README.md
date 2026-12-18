# Project 15 - MCP server and client

Difficulty: ⭐⭐⭐
Estimated time: 1 week
Status: spec (reference: [04 Tools and MCP](../../04-tools-and-mcp/), the module's MCP demos)

## Problem

Build one MCP server exposing a synthetic inventory domain (list items, check stock, reserve item) and two different clients that consume it. The project's core is the protocol boundary: auth at the server, per-consumer scopes, and the version pinning that lets clients survive server evolution ([04/05](../../04-tools-and-mcp/05-tool-discovery-and-registries.md)).

## Requirements

1. An MCP server over stdio (local) with three tools, structured errors, and a per-client authorization table.
2. Two clients with different scopes: a full consumer and a read-only consumer.
3. Contract tests pinning the server's schema, run against every server change.
4. A reservation tool that is idempotent (the same reservation twice returns the first result).
5. Tests: authz denial for the read-only client, contract conformance, idempotency, structured error passthrough.

## Evaluation

Golden set: fifteen requests with expected tool calls; metrics: authz correctness (100 percent of denied calls denied at the server), contract-test pass rate, zero double-reservations under replay.

## Failure scenarios

Server schema change without version bump (contract test must fail); unauthorized reservation; server down (client degrades with a clear error, never hangs).

## Security

Auth at the server boundary; the card advertises, the server enforces; no client holds the other's credentials.

## Extensions

Add a second transport (streamable HTTP) behind the same tool set; add rate limiting per client at the server.

## Solution

Reference patterns: [04/03 MCP servers](../../04-tools-and-mcp/03-mcp-servers.md), [04/04](../../04-tools-and-mcp/04-mcp-client-in-langgraph.md), and the repo's MCP demos.

## Interview guide

See [INTERVIEW.md](INTERVIEW.md).
