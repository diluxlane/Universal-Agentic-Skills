# Changelog

All notable changes to this project are recorded here. The format follows Keep a Changelog; versioning follows Semantic Versioning once a licence and a first release exist.

## [1.0.0] - 2026-12-12

### Changed

- `LICENSE` copyright holder set to `Zyberlane` (`Copyright (c) 2026 Zyberlane`), 2026-12-11. The licence body is unchanged MIT text. `README.md`, `licenses/README.md` and this file updated to match.

- `scripts/router.py` rewritten: BM25 scoring over field-weighted terms, curated synonyms, registry cues, six-item shortlist. Top-five recall held at 13 of 26; strict top-1 38 of 40 on an author-written suite; plan coverage 4 of 10 (was 3).
- `tests/test_registry.py` - routing docstring corrected to the measured figures, top-1 and plan-ordering tests added (15 tests).

### Added

- `LICENSE` - MIT for original material, copyright holder `Zyberlane` (settled 2026-12-11).
- `registry/routing-cues.json` - request-language cues for all 53 routable skills.
- `evaluations/top1-cases.jsonl` - 40 prompts with one predeclared target each, scored strictly top-1.
- `scripts/router.py` - ordered `plan` output: a shortlist becomes steps with dependencies first.

- `skills/universal-master/` — controller, routing policy, run state.
- Twenty functional controllers under `skills/universal-master/controllers/`.
- 33 domain skills across 17 domains, each with references, examples, quality checklist, test cases and limits.
- 12 knowledge modules in `knowledge/`.
- `registry/` — skills, sources, dependencies, compatibility.
- `scripts/validate.py`, `scripts/router.py`, `scripts/contrast.py`.
- `tests/` — contrast and registry suites, standard library only.
- `evaluations/` — rubric, routing cases, adversarial gate cases.
- `workflows/` — four multi-skill compositions.
- `docs/` — architecture, install, compatibility, maturity, security, release checklist, reporting.
- `tools/catalog.md` — external projects as links only.

### Known gaps

- No host compatibility verified.
- No independent review; no level above L3 claimed.
