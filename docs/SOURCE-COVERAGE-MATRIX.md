# Source coverage matrix - 2026-11-26

Research performed for the curriculum upgrade. Access levels are recorded accurately per the source-access policy: nothing behind authentication was accessed; no protected book content was scraped or reproduced. All new curriculum material is original.

## Source access register

| Source | Access level | Evidence |
|---|---|---|
| Book 1 - "An Illustrated Guide to AI Agents" (Grootendorst and Alammar, O'Reilly 2026) | Official public code repository + publisher listing | github.com/HandsOnLLM/An-Illustrated-Guide-To-AI-Agents (chapter list, approach, reviews); OverDrive library listings (public description) |
| Book 2 - "Building Applications with AI Agents" (Albada, O'Reilly 2025) | Public publisher description only | OverDrive/publisher listings: title, date, learning objectives; no public table of contents found |
| Book 3 - "Agent Skills" (Soares, O'Reilly 2026) | Public publisher description only | OverDrive listing: description and takeaway bullets; no public table of contents found |
| Book 4 - "Harness Engineering" (Huang, Packt 2026) | Official public companion repository | github.com/PacktPublishing/Harness-Engineering-Design-Patterns (full pattern list, harness definition, lab structure); author's public article |
| Agent Skills specification | Official specification page | agentskills.io/specification.md - complete format spec (frontmatter, structure, progressive disclosure, validation) |
| LangGraph / LangChain / MCP / A2A / OpenTelemetry / OWASP agentic security | Official documentation | verified in earlier maintenance passes of this repository (see CHANGELOG 0.3.x) and re-verified where the new modules cite them |

## Coverage matrix

Status key: Complete / Partial / Missing / Outdated / Duplicate / Unverified. "File" columns reference the existing repository location that owns the topic after this upgrade.

| Source | Topic | Access level | Existing file | Coverage | Proposed action | Priority | Validation |
|---|---|---|---|---|---|---|---|
| Book 1 | Agent anatomy and mental models | code repo | 01-foundations/01 | Partial | Add framework-free agent chapter (G4) to complete the anatomy-to-build arc | P0 | Chapter + keyless demo + tests |
| Book 1 | LLM fundamentals, tokens, context | code repo | 01-foundations/03 | Complete | Keep; add original diagram | P1 | Diagram review |
| Book 1 | Reasoning models | code repo | 01-foundations/03 | Partial | Add a reasoning-models section with original example | P1 | Chapter edit |
| Book 1 | Memory (agent) | code repo | 03-agents-in-practice/02 | Complete | Keep; add memory architecture diagram | P1 | Diagram |
| Book 1 | Tool use | code repo | 04-tools-and-mcp/01 | Complete | Keep | - | Existing tests |
| Book 1 | Planning | code repo | 05-agentic-patterns/02 | Complete | Keep | - | Existing |
| Book 1 | Evaluation | code repo | 06-evals-and-observability/ | Complete | Keep | - | CI eval gate |
| Book 1 | Multi-agent collaboration | code repo | 07-multi-agent-and-a2a/ | Complete | Keep | - | Existing |
| Book 1 | Multimodal agents | code repo | 09-emerging-topics + project 06 | Complete | Keep | - | Existing |
| Book 1 | Coding agents | code repo | 09-emerging-topics/03 + project 04 | Complete | Keep | - | Existing |
| Book 1 | Framework-free agent (TinyAgent approach) | code repo | none | Missing | New chapter 06 + `examples/minimal_agent_demo.py` + tests | P0 | Demo runs keyless; tests assert loop/termination |
| Book 2 | Agent application design | description | 03-agents-in-practice/ + 08-production/ | Partial | Add application-architecture chapter to module 08 (async, background jobs, queues) | P1 | New chapter + demo |
| Book 2 | Single vs multi-agent trade-offs | description | 05-agentic-patterns/08 | Complete | Keep | - | Existing |
| Book 2 | Deployment and reliability | description | 08-production/ | Partial | Add circuit breakers/retry budgets chapter (G-G2 adjacent) | P1 | New chapter |
| Book 3 | Skills fundamentals and packaging | description | none | Missing | Module 11 chapters 01-05 | P0 | Chapters + spec-conformant skills |
| Book 3 | Skill design and task structuring | description | none | Missing | Module 11 chapters 04-08 | P0 | Chapters + runtime |
| Agent Skills spec | SKILL.md format, frontmatter, validation | official spec | none | Missing | Module 11 chapters 02-03 + runtime validates against spec rules | P0 | Runtime tests (name/description constraints, match to directory) |
| Agent Skills spec | Progressive disclosure | official spec | none | Missing | Module 11 chapter 05 + runtime implements 3 stages | P0 | Runtime tests (metadata-only until activation) |
| Agent Skills spec | allowed-tools / security | official spec | none | Missing | Module 11 chapter 15 + runtime enforces per-skill tool allowlists | P0 | Security tests (unauthorized tool rejected) |
| Book 4 | Harness vs framework; control plane | companion repo | none | Missing | Module 12 chapters 01-02 | P0 | Chapters + harness demo |
| Book 4 | Graduated autonomy, approval gates | companion repo | 03-agents-in-practice/04 (HITL) | Partial | Module 12 chapter 03 extends HITL into autonomy ladders; harness implements gates | P0 | Harness tests (gate blocks unapproved action) |
| Book 4 | Identity and least privilege | companion repo | 08-production/06 (partial) | Partial | Module 12 chapter 04; harness deny-by-default authorization | P0 | Harness tests (default deny) |
| Book 4 | Intent validation and task contracts | companion repo | none | Missing | Module 12 chapter 05 | P0 | Harness contract checks |
| Book 4 | Context trust and provenance | companion repo | none | Missing | Module 12 chapter 06 + Module 13 chapters on context poisoning | P0 | Security demo tests |
| Book 4 | Memory governance | companion repo | 03-agents-in-practice/02 (mechanics) | Partial | Module 12 chapter 07 (governance layer over the Store) | P0 | Harness memory policy tests |
| Book 4 | Execution budgets | companion repo | 02-langgraph-core/05 (recursion cap) | Partial | Module 12 chapter 08; harness enforces step/time/token budgets | P0 | Harness tests (budget exhaustion) |
| Book 4 | Runtime steering, cancellation, recovery | companion repo | none | Missing | Module 12 chapters 09-11; harness implements cancel/recover | P0 | Harness tests (cancel mid-run; recover from checkpoint) |
| Book 4 | Audit logging and traces | companion repo | 06-evals-and-observability/05 | Partial | Module 12 chapter 12; harness emits structured traces | P0 | Trace schema tests |
| Book 4 | Fleet coordination | companion repo | none | Missing | Module 12 chapter 13 (concepts; links to owner's Harness-Engineering repo) | P1 | Chapter |
| Book 4 | Data governance | companion repo | 08-production/06 (partial) | Partial | Module 12 chapter 14 | P1 | Chapter |
| OWASP agentic security | Prompt injection (direct/indirect) | official docs | 01-foundations/04 (one section) | Partial | Module 13 dedicated chapters + safe demonstrations | P0 | Injection canary tests |
| OWASP agentic security | Untrusted tool outputs, context poisoning | official docs | none | Missing | Module 13 chapters + `examples/agent_security_demo.py` | P0 | Security tests with synthetic data |
| OWASP agentic security | Memory poisoning, excessive permissions, supply chain | official docs | none | Missing | Module 13 chapters | P0 | Chapters + tests |
| MCP spec | MCP security (authz at server, tool output trust) | official docs | 04-tools-and-mcp/03 | Complete | Keep; Module 13 cross-references | - | Existing |
| Master task | START-HERE beginner path | - | learning-paths/from-zero.md | Partial | New top-level `START-HERE.md` wiring the from-zero path + setup | P0 | Link check |
| Master task | Assessment system | - | interview/quizzes/ | Partial | New `assessments/`: diagnostic, module quizzes for new modules, coding/debugging/architecture/production-readiness/capstone, 100-point rubric, remediation | P1 | Assessment files + answer keys |
| Master task | Interview coverage for new topics | - | interview/questions/ | Missing for new topics | Banks 10-13 (skills, harness, security, context/memory engineering) + coding-exercises bank | P1 | Banks with model answers |
| Master task | Original diagrams | - | 10 files with Mermaid | Partial | Diagram pass: every new chapter ships one where meaningful; existing key chapters get diagrams | P1 | Render check (mermaid syntax) |

## Non-actions (verified as already strong)

- Modules 02 (LangGraph core) and 06 (evals): current APIs, keyless, tested - no rewrite.
- MCP/A2A protocol chapters: current revisions, explicitly marked - keep.
- Interview module 10: recent, original, cross-linked - extend only where new topics demand it.
- Project solutions 01-10: complete - extend the catalog, do not touch existing specs.

## Attribution policy for new material

Every new module credits the verified public source that informed it (book + access level, spec, or official documentation) in a References section, and states that the material is an original treatment, not a reproduction. The four books are linked via their official catalog or publisher pages; no book content is copied, and the study guides in `book-notes/` are explicitly supplementary analytical reading guides.
