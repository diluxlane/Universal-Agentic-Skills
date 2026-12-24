# Limits and change history: paste-safe-html-typesetting

## Scope

Convert an article to inline-styled HTML that survives a styling-hostile editor, using a component library, article-type recipes and a validator.

## Limits

- Editor behaviour changes without notice; a validator run is evidence for that day, not a guarantee.
- Inline styling is verbose and hard to hand-edit; it is a delivery format, not a source format.
- Accessibility is limited by the editor: heading structure and alt text can be preserved, focus behaviour cannot.
- Recipes and themes are for a specific publication voice; a new voice needs a new theme, not a recolour.
- Text expansion and right-to-left languages need their own checks.

## Out of scope

- Web pages, landing pages and app UI, which should use real stylesheets.
- Image production, illustration and photography.
- Publishing, scheduling and platform analytics.
- Translation and localisation workflows.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-24 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`. The source's six theme libraries and its Chinese-language copy are not reproduced.
