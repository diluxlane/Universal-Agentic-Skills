# Changelog

All notable changes to this project are recorded here. The format follows Keep a Changelog; versioning follows Semantic Versioning once a licence and a first release exist.

## [Unreleased]

### Added

- `vibe-coded-app-audit` (defensive security): audit an AI-built application in the order that finds the holes fastest. Stack detection, an outside scan of the deployment, a critical-first code audit across nine areas, the proof tests for the top findings, and a severity-ordered report with a project score. L2: method merged from five public sources and structurally validated, not yet run against a live third-party app.
- `frontend-design` (UI/UX design): set a visual direction before code. A token plan of named colours, type roles and a text wireframe; the typographic tells that make a page read as generated; the five generated-design clusters named as defaults to avoid. L2.
- `grilling-interview` (reasoning): settle a plan with a design tree, a frontier of settled-prerequisite questions, numbered rounds with a recommendation each, facts looked up rather than asked, and no work before confirmation. L2.
- `html-to-video` (video production): render video from HTML by seeking a paused timeline. The twelve-rule render contract, the project shape, the check-then-render loop, and verification of the output file. L2.
- `video-component-library` (video production): assemble a video from live HTML/GSAP components. Beats before pieces, theme before captions, one move per beat, sound last, and the design rules that keep the result from reading as assembled. L2.
- `finding-and-vetting-skills` (engineering): find an existing agent skill before writing one, vet it on installs, source, activity and its own text, present it with the exact command, install only on an explicit yes. L2.
- `short-form-video-marketing` (marketing): organic short-form video for a business that can film it. An intake gate and a one-screen profile, the decision-first creative method, three opening types, the script shape that keeps spoken lines and shot directions apart, and six fixed deliverables (idea, script, hook grade, audit, seven-post plan, weekly review per thousand views). L1: method restated from a coaching instruction set and structurally validated, never run against a live account.
- `ai-film-production-system` (video production): the production order for a model-generated film, asset IDs and versioning, the shot-list contract, the five-part prompt anatomy, the three-depth slop ladder with one change per run, the location and material method, character sheets by selection, and credit discipline. L1: distilled from a 104-slide vendor workshop deck and structurally validated, not yet run end to end against a real film.

### Changed

- `registry/skills.json` grows from 89 to 95 entries; `registry/sources.json` from 66 to 76 sources; new router cues for all six skills; `tools/catalog.md` gains seven project rows and a corrected skills-CLI row; `CREDITS.md` gains a public-agent-skills table.
- Usage guide regenerated.
- `registry/skills.json` grows from 88 to 89 entries; `registry/sources.json` from 65 to 66 sources; new request-language cues for the router.
- `ugc-script-and-montage` gains a boundary line: organic short-form video is `short-form-video-marketing`, not that skill.
- Usage guide regenerated.

### Notes on the filter

- `short-form-video-marketing`: the source repository declares no licence and carries no licence file, so it is citation-only. The method is restated in original words; no source text is reproduced, the coach's chat framing and host setup steps are dropped, and the business-profile block is re-scoped as a short form of a context document rather than a second profile artifact.
- The source is a vendor workshop deck with no open licence. Only the method is published, in our own words, credited as citation-only; the vendor pitch, product and model names, credit prices, UI steps, promotional code and course offers are excluded by decision, and no slide text or image is reproduced.

### Notes on the filter

- The six skills are rewrites, not copies. Four of the ten sources are MIT and one is Apache-2.0: the method is restated and the licence credited. `Seezo-io/cursor-security-rules` declares no licence, so it is citation-only and nothing from it is reproduced.
- Personal identifiers, internal paths, private skill ids, owner-specific rules and private ledger references were removed or re-scoped. Cross-references point at public skills only.
- Tool-specific notes from the private library were not published as skills: the tools are catalogued as links instead, and the methods they support live in the two skills above.

## [1.4.0] - 2026-12-24

### Added

- Four domain skills from the same source batch, rewritten and re-scoped: `isometric-explainer-figures` (graphic design), `antialgorithm` (writing), `seo-audit-suite` (SEO) and `landing-page-build` (marketing).
- `registry/skills.json` grows from 72 to 76 entries; `registry/sources.json` from 61 to 64 sources.

### Changed

- The router shortlist is now seven entries instead of six. With the library at 72 skills the six-slot shortlist was dropping a more specific skill on existing cases, and the top-five recall floor in the test suite could no longer be held. At seven slots the floor holds at 13 of 26 with the router change alone. The floor itself is unchanged.
- Two request-language cues added to `responsive-qa` (a landing page on a phone, an order button on a phone), which is where those requests actually belong.
- `README.md` catalogue and `docs/maturity.md` counts updated to 55 domain skills; usage guide regenerated.

### Notes on the filter

- Still held in the private library and not published: a marketing operations set, a paid-media system, a Blender automation package, an engineering lifecycle set, a frontend craft system and a taste/copy skill. Each is either third-party software to install, a corpus we should not republish, or overlaps skills already here.
- No source's assets, examples, checklists or partner integrations are bundled.

### Known gaps

- The new skills are L2: structurally validated and self-checked, not independently run against real fixtures.
- No host compatibility verified.

## [1.3.0] - 2026-12-24

### Added

- One domain skill from a second source batch, rewritten and re-scoped: `youtube-channel-skills` (video production).
- `registry/skills.json` grows from 71 to 72 entries; `registry/sources.json` from 60 to 61 sources.

### Changed

- `README.md` catalogue and `docs/maturity.md` counts updated to 51 domain skills; usage guide regenerated.

### Notes on the filter

- Sources read and not published in this batch: a frontend craft system whose playbooks and scripts are third-party code, a marketing operations set whose benchmarks are uncited, a paid-media system that is an installer rather than a method, a Blender automation package and an engineering lifecycle set. They stay in the private library as pointers; the two ideas worth carrying from the last one, a written constraint contract and a fresh-context adversarial review, are noted privately for a future skill.
- Three further candidates (isometric explanatory figures, a search audit order, and a skill against generic creative output) were written and held back: with any of them in the registry the six-slot routing shortlist lost a more specific skill on an existing case and the top-five recall floor broke. At seven slots the recall returns to 13 of 26, so the constraint is the shortlist size, not the skills. That is a deliberate decision for the owner rather than a quiet change to the router.
- No source's assets, examples, checklists or partner integrations are bundled.

### Known gaps

- The new skills are L2: structurally validated and self-checked, not independently run against real fixtures.
- No host compatibility verified.

## [1.2.0] - 2026-12-24

### Added

- Six domain skills from a design and marketing source batch, each rewritten and re-scoped: `brand-mark-design`, `ui-review-rules`, `style-direction-registry` and `figma-file-structure` (graphic design), `paste-safe-html-typesetting` (marketing) and `interaction-laws` (UI/UX design).
- `registry/skills.json` grows from 65 to 71 entries; `registry/sources.json` from 54 to 60 sources, each with a licence and a usage decision.

### Changed

- The `count` field in `registry/skills.json` is now the true entry count; it had been left at 54 while the list grew to 65.
- `README.md` catalogue and `docs/maturity.md` counts updated to 50 domain skills.

### Notes on the filter

- Three sources in this batch were read and not published: a 147-skill marketing collection whose benchmarks are uncited and market-specific, a third-party Unity editor automation package, and a landing-page skill that is mostly heuristics we already cover and that displaced a more specific skill in the router shortlist. All three stay in the private library as pointers.
- One repository sent as a separate source is an identical copy of another already imported; it was recorded as a duplicate rather than given a parallel skill.
- One source is AGPL-3.0. Its text and code are not reproduced; the public skill is an original description of the pipeline with the source cited.
- No source's asset library is bundled: not the reference logo library, not the style token files, not the searchable design corpus.

### Known gaps

- The new skills are L1 or L2: structurally validated and self-checked, not independently run against real fixtures.
- No host compatibility verified.

## [1.1.0] - 2026-12-24

### Added

- Eleven domain skills closing the gap since the 2026-12-13 sync, each with references, test cases and limits: `supervised-desktop-control` and `voice-desktop-agent` (computer use), `video-synced-product-state` (web development), `aesthetic-critique` and `fluid-interface-motion` (UI/UX design), `print-layout-as-code` (graphic design), `motion-principles` and `directed-short-film` (motion design), `caption-and-audio-craft` (video production), `source-first-security-audit` (defensive security) and `photos-to-3d-reconstruction` (3D and CAD, a new domain).
- `registry/skills.json` grows from 54 to 65 entries; `registry/sources.json` from 43 to 54 sources, each with a licence and a usage decision.

### Changed

- `README.md` catalogue and `docs/maturity.md` counts corrected: fifteen knowledge modules, 44 domain skills. The previous text still said twelve and 33.
- New sources are cited only; nothing from them is bundled. Two of them state no licence (a reference website and a supplied skill package) and are described in original words with no files copied.

### Known gaps

- No host compatibility verified.
- The new skills are L2: structurally validated and self-checked, not independently run against real fixtures.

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
