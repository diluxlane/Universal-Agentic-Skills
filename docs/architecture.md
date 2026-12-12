# Architecture

## Layers

```
request
  └── skills/universal-master/SKILL.md      controller: mode, routing, verification, report
        ├── skills/universal-master/controllers/*   twenty functional controllers
        ├── skills/<domain>/<skill>/SKILL.md        domain skills (procedures)
        ├── knowledge/*.md                          knowledge modules (no procedure)
        └── tools/catalog.md                        external tools (links only)
```

## Why three kinds of thing

A **procedure** can be tested. A **knowledge module** cannot: it is a reference that informs judgement. An **external tool** is neither: it is someone else's software, and this project only points at it.

Mixing them is what makes skill libraries untrustworthy: a course summary presented as an executable procedure looks like a capability and behaves like a wish. The registry therefore carries a `type` for every entry, and the maturity level says what has actually been demonstrated.

## Package layout

Each skill follows the Agent Skills layout:

```
skills/<domain>/<skill-name>/
  SKILL.md            frontmatter + the operational contract
  references/
    sources.md        what the skill rests on, with links
    workflow.md       the steps with the artefact each produces
    examples.md       synthetic worked examples
    quality-checklist.md  what evidence closes each check
  tests/cases.md      evaluation fixtures
  LIMITS.md           scope, out-of-scope, change history
```

`scripts/` and `assets/` are optional and are not used here: the only executable code is `scripts/contrast.py`, which is small, reviewed and tested.

## Runtime

There is no runtime. Two optional conveniences:

- `scripts/router.py` — deterministic shortlist from the registry, then an ordered plan. Scoring is BM25 over field-weighted terms (skill id, request-language cues from `registry/routing-cues.json`, category, summary, triggers, inputs/outputs) with a small synonym bridge for ordinary phrasing. It prints a plan and never executes anything.
- `scripts/validate.py` — the structural gate, also used in CI.

A host that reads `SKILL.md` files needs nothing else. An adapter that maps tools and permissions is described in `adapters/README.md`.

## Data flow and privacy

Nothing in this repository is generated from a person's private data. Examples are synthetic. The registry carries no identifiers. The validator's identifier scan runs on every build and is one of the release gates.
