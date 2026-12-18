# Implementation tracker - curriculum upgrade 2026-11-26

Branch: `feat/agentic-ai-curriculum-upgrade` (from `main` @ `a6a63f2`).
Protocol: one logical change per commit, pushed individually; all commits under Adil Shamim <157037615+AdilShamim8@users.noreply.github.com>.

| Task | Priority | Status | Files affected | Evidence | Test results | Blockers |
|---|---|---|---|---|---|---|
| Repository audit | P0 | done | docs/REPOSITORY-AUDIT.md | 3c7294e | baseline gates green at a6a63f2 | none |
| Source coverage matrix | P0 | done | docs/SOURCE-COVERAGE-MATRIX.md | 670549c | access levels recorded | none |
| Implementation tracker (this file) | P0 | ongoing | docs/IMPLEMENTATION-TRACKER.md | updated per phase | - | none |
| START-HERE.md beginner entry | P0 | todo | START-HERE.md, README.md | - | link check | none |
| Framework-free agent chapter + demo + tests | P0 | todo | 01-foundations/06, examples/minimal_agent_demo.py, tests | - | demo + tests | none |
| Module 11 Agent Skills (16 files) | P0 | todo | 11-agent-skills/ | - | chapters | none |
| Skill runtime + 5 example skills + tests | P0 | todo | examples/skill_runtime_demo.py, skills/*, tests | - | ruff/mypy/pytest | none |
| Module 12 Harness Engineering (15 files) | P0 | todo | 12-harness-engineering/ | - | chapters | none |
| Agent harness implementation + tests | P0 | todo | examples/agent_harness_demo.py, tests | - | deny-by-default, budgets, gates, traces, recovery | none |
| Module 13 Agent Security (15 files) | P0 | todo | 13-agent-security/ | - | chapters | none |
| Security safe demos + tests | P0 | todo | examples/agent_security_demo.py, tests | - | synthetic data only | none |
| Book study guides (4) + mapping | P1 | todo | book-notes/ | - | access levels honest | none |
| Diagram pass (existing chapters) | P1 | todo | modules 01-10 chapter files | - | mermaid render check | none |
| New projects (non-duplicating) | P1 | todo | projects/11-22 + solutions | - | keyless tests | none |
| Interview banks for new topics + coding bank | P1 | todo | interview/questions/10-13, coding | - | model answers | none |
| Assessments system | P1 | todo | assessments/ | - | answer keys separate | none |
| Retrieval questions + review checkpoints | P1 | todo | module chapters + review files | - | - | none |
| README/ROADMAP/REFERENCES/CHANGELOG integration | P1 | todo | root docs | - | link check | none |
| Cross-repo links (6 verified repos) | P1 | todo | README/REFERENCES/awesome | - | links verified 200 | none |
| Final validation + PR | P0 | todo | - | - | full gate suite | none |

## Decision log

1. Module numbering: new modules are 11/12/13 (not 10/11/12) to preserve public URLs of `10-interview-preparation`.
2. Website: none exists; per the master task's own priority, the curriculum takes precedence - no new site in this pass. Decision recorded in the audit.
3. All new runnable code is keyless with deterministic scripted decision layers, matching the repository's existing convention and CI constraints.
4. Book research access: two books researched via official public code/companion repositories, two via public publisher descriptions only. The study guides state this per guide; no content is reproduced.
5. Security demonstrations use synthetic data and in-process mock services only.

## Progress log

- 2026-11-26: audit (3c7294e), coverage matrix (670549c) committed. Branch total 253.
