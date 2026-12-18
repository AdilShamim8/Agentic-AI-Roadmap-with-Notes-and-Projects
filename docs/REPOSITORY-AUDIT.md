# Repository audit - 2026-11-26

Baseline commit: `a6a63f2` (251 commits on `main`, clean working tree). Auditor role: multidisciplinary review per the master task - engineering, architecture, curriculum, learning science, security, QA.

## 1. Architecture and inventory (actual, not README-claimed)

| Area | Count | Location |
|---|---|---|
| Teaching modules | 9 (58 chapters + 9 READMEs) | `01-foundations` .. `09-emerging-topics` |
| Interview module | 1 (27 chapters + README) | `10-interview-preparation` |
| Question banks | 19 files (~210 questions) | `interview/questions/` |
| Self-assessment quizzes | 10 files (90 questions) | `interview/quizzes/` (+45-row CSV) |
| Projects | 10 + complete solutions | `projects/`, `projects/-solutions/` |
| Runnable demos | 37 keyless Python files | `examples/` |
| Tests | 16 test functions (2 model-gated) | `examples/tests/` |
| Datasets | 2 CSVs (30-row eval golden set, 45-row quiz) | `datasets/` |
| Field guide / job market / learning paths | 8 + 4 + 7 files | `field-guide/`, `job-market/`, `learning-paths/` |
| Markdown files total | 271 | repo-wide |
| Python sources | 46 (ruff+mypy clean) | `examples/` |
| CI | 3 jobs: lint (ruff+mypy), tests (keyless), eval gate | `.github/workflows/` |

GitHub Pages: none (API 404). Deployment: none required - this is a curriculum repository with runnable local examples.

## 2. Baseline test results

Run at baseline `a6a63f2` with the pinned toolchain (`ruff==0.17.x` line, `mypy==2.4.0`, project deps installed):

- `ruff check examples/` - all checks passed
- `mypy examples/` - success, 46 source files, no issues
- `pytest -q` - 14 passed, 2 skipped (model-gated tests skip keyless by design)
- `python examples/run_evals.py` - passed; intent/tool accuracy 0.933 vs 0.933 baseline
- Internal link check - 1,036 links, 0 broken
- GitHub Actions on `main` - all runs green at baseline

Environmental note (documented, not a repo defect): the audit sandbox initially reported 6 test failures; cause was the sandbox's Python environment having been recycled (missing dependencies), not the repository. After `pip install -e .` with the pinned toolchain, all gates pass and CI on the same commit is green. No repo change was needed.

## 3. Strengths to preserve

1. Eval-first discipline is real, not cosmetic: a 30-row golden set, an honest 93.3 percent baseline, and a CI gate that blocks regressions keylessly.
2. Every example runs without API keys (scripted decision layers), so the entire curriculum is testable offline and in CI without secrets.
3. Protocol coverage is current: MCP 1.x line (2025-11-25 revision, streamable HTTP), A2A v1.0 wire format; deprecated transports (SSE, 0.2.x A2A) are explicitly marked.
4. Projects have complete reference solutions; every project README links an `INTERVIEW.md` with presentation guidance.
5. The interview layer (banks, quizzes, module 10) is original, question-dense, and cross-linked from every module README.

## 4. Missing or incomplete topics (verified gaps)

| # | Gap | Evidence | Priority |
|---|---|---|---|
| G1 | Agent Skills module - no chapters, no skills, no runtime | no `skills/`, no module dir | P0 |
| G2 | Harness Engineering - no control-plane curriculum; `08-production` covers deploy/ops but not harness concepts | module list | P0 |
| G3 | Agent Security - scattered (tool-layer notes in 04, safety chapter in 09, repo policy in SECURITY.md); no dedicated threat-model curriculum | module list | P0 |
| G4 | Framework-free agent - module 01 has no "build a minimal agent without a framework" chapter | 01 chapter list | P0 |
| G5 | Book study guides for the four research books | none exist | P1 |
| G6 | Assessment system - quizzes exist, but no diagnostic, coding/architecture/debugging/production-readiness assessments, capstone, or mastery rubric | `interview/quizzes/` only | P1 |
| G7 | Diagrams - 10 files contain Mermaid (7 are project READMEs); teaching chapters contain none. Target across repo: 50 original diagrams | grep count | P1 |
| G8 | Interview banks lack skills/harness/security/context-engineering topics; no coding-exercises bank | bank list | P1 |
| G9 | Projects - 10 of ~20 target archetypes; missing: framework-free agent, structured-output agent project, human-approved workflow, MCP server+client project, async app agent, coding-sandbox agent, skills registry, skill-enabled runtime, policy harness, durable agent, multi-agent benchmark, platform capstone | projects list | P1 |
| G10 | No `START-HERE.md` top-level entry; `learning-paths/from-zero.md` exists but is not surfaced as the beginner on-ramp | root listing | P1 |
| G11 | No `REFERENCES.md`; `awesome.md` covers papers/tools but not the four books or official specs | root listing | P1 |
| G12 | Lesson structure varies: chapters carry objectives/prerequisites consistently, but retrieval questions and mastery checkpoints are not per-chapter (they live in the interview layer) | chapter samples | P2 |

## 5. Broken functionality and technical debt

- None open. Historical issues (19 missing demos, dead links, stale claims) were resolved in earlier maintenance passes; the link checker and CI confirm zero regressions at baseline.
- Local artifact: `agentic_ai_roadmap.egg-info/` regenerates from editable installs; it is gitignored and never committed.

## 6. Security and privacy review

- No credentials or personal data in the tree (verified in earlier passes; `.env.example` carries names only).
- `SECURITY.md`, issue-template routing, and keyless CI already present.
- The new security module (G3) must use synthetic data and mock services only; no live targets. Same constraint applies to harness and skills runtimes.

## 7. Learning-experience review

- Beginner accessibility: prerequisites are declared per module, and `learning-paths/from-zero.md` exists, but there is no single "start here" entry that assumes basic Python only.
- Sequencing is sound (01-03 fundamentals before tools/patterns); the new modules must slot after 08/09 (skills and harness assume production context).
- New material will follow the 15-part lesson structure from the master task where it fits without bloating existing chapters: new chapters adopt it fully; existing strong chapters get diagrams and retrieval questions added rather than rewrites.

## 8. Implementation priorities

P0: audit + research matrix (this document set), START-HERE + beginner path, framework-free agent chapter + demo, Module 11 Agent Skills (curriculum + runtime + 5 skills + tests), Module 12 Harness Engineering (curriculum + runnable harness + tests), Module 13 Agent Security (curriculum + safe demos + tests).

P1: book study guides + mapping, diagram system, new projects, interview expansion, assessments, production/module-08 gap-fills.

P2: extended benchmarks, additional learning paths, website (deferred - no Pages site exists; per the master task, curriculum takes priority over creating one).

Numbering decision: the master task suggests modules 10/11/12 for Skills/Harness/Security. This repository already has `10-interview-preparation` with public URLs; preserving them, the new modules become `11-agent-skills`, `12-harness-engineering`, `13-agent-security`.
