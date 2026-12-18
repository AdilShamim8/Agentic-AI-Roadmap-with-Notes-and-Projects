# Skill portability

Module: 11-agent-skills
Chapter: 13-skill-portability
Status: beta
Last reviewed: 2026-11-26
Estimated time: 30 minutes

## Learning objectives

- Write skills that load correctly across runtimes
- Know what is portable (format), what is constrained (environment), and what is runtime-specific (extensions)
- Use `compatibility` and `allowed-tools` honestly

## Prerequisites

- [12 Skill registries](12-skill-registries.md)

## Why this matters

The specification's point is the portability: a skill written once loads in any spec-compatible runtime. In practice portability is a spectrum, and the honest position on that spectrum is a design decision. A skill that quietly depends on one product's extensions is a lock-in wearing an open format; a skill that uses nothing but the common core works everywhere and does less.

## The three layers

```mermaid
flowchart TD
    P["Portable core\nSKILL.md, frontmatter, progressive disclosure,\nplain Markdown body, relative file references"]
    C["Constrained layer\nscripts (language and packages),\ncompatibility field, assets that need specific tools"]
    R["Runtime-specific layer\nallowed-tools vocabularies,\nmetadata keys a runtime defines,\nvendor extensions"]
```

- The portable core: the format itself. A body of plain Markdown, spec-valid frontmatter, references one level deep, no assumptions about who is reading. Skills in this layer are text - they port everywhere a runtime exists.
- The constrained layer: scripts and assets. A Python script needs Python; a script importing pandas needs pandas. The `compatibility` field is the honest declaration: "Requires Python 3.11+ and pandas". A runtime without the dependency should decline gracefully, not crash at step two.
- The runtime-specific layer: the `allowed-tools` vocabulary is experimental and product-specific (`Bash(git:*)` in one ecosystem means something precise there and nothing elsewhere). Metadata keys a particular runtime defines. Fine to use - in addition to the portable core, never instead of it.

## The portability discipline

1. Body in plain Markdown, spec frontmatter only. If the body cannot be read and followed by any capable agent, the portability claim is marketing.
2. Scripts declare their needs in `compatibility`, and degrade honestly: a missing dependency produces a clear "this skill requires X" error the runtime can surface, not an import traceback.
3. Runtime-specific features carry a portable fallback: if `allowed-tools` constrains something, the body still states the requirement in prose ("this skill requires shell access") so a runtime that ignores the field knows.
4. File references stay relative and one level deep - absolute paths and nesting are the portability bugs that only appear on someone else's machine.

## Worked example

The five skills in [skills/](../../skills/) are written to the portable core plus a constrained layer: their scripts use the Python standard library only, so the compatibility declaration is minimal ("Requires Python 3.10+"). They could run anywhere a spec-compatible runtime can execute Python - the standard-library-only rule is what buys that, at the cost of writing a CSV audit without pandas. That cost is the portability trade made explicit.

## Common mistakes

- "Portable" skills with undeclared dependencies - they port until first run.
- Bodies written against one product's prompt conventions, referencing UI or features only that product has.
- Testing portability never: the only honest test is loading the skill in a second runtime. If you have only one, at minimum validate against the spec and keep to the core layer.

## Independent exercise

Take one of the repository's skills and identify each element's layer: core, constrained, or runtime-specific. Then write what would break, and where, if you pointed a runtime with no Python at it - and what the compatibility field should say to make that failure honest.

## Retrieval questions

1. Name the three layers and what lives in each.
2. What does the `compatibility` field exist to declare?
3. Why do relative, one-level file references matter for portability?
4. What is the honest test of a portability claim?

## Mastery checkpoint

You can read any skill and sort its parts into the three layers, and write the compatibility declaration that makes its constraints honest.

## References

- [Agent Skills specification](https://agentskills.io/specification.md) - the portable core, defined

## Previous and next

Previous: [12 Skill registries](12-skill-registries.md). Next: [14 Skill evaluation](14-skill-evaluation.md).
