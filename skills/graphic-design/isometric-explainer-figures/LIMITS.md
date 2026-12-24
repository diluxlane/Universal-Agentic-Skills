# Limits and change history: isometric-explainer-figures

## Scope

Design and build an isometric explanatory figure as a real object, with a model that drives both the parts and the readout, verified geometry and an optional print.

## Limits

- Only works for concepts that map to a physical mechanism; abstractions without a machine are better served by a diagram.
- Effort scales with part count, and the quality bar is a dense, consistent scene.
- The geometry checks need a renderer and a runtime.
- Depth sorting and reserved slots are engineering decisions the author has to get right; a wrong order is visible only at certain angles.
- Nothing here judges whether the metaphor explains the idea to a particular audience.

## Out of scope

- Charts, data visualisation and statistical graphics.
- Full 3D modelling and offline rendering pipelines.
- Copywriting the explanation around the figure.
- Publishing or hosting.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-24 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`. The source's kit, examples and audit tooling are not included.
