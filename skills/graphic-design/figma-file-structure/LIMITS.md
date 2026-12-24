# Limits and change history: figma-file-structure

## Scope

Structure, token layers, naming, auto layout, binding and review of a Figma file.

## Limits

- Requires a way to read and write the file programmatically (a plugin or an MCP); the principles hold without one but the checks do not.
- The rules assume a token-based system; a one-off file for a single static mockup does not need this weight.
- Figma's own API and panel behaviour change; specific calls and menu names are out of scope here.
- Structure does not make a design good. A perfectly bound file can hold a poor layout.

## Out of scope

- Choosing the visual values: typeface, palette, scale ratios, radii.
- Prototyping behaviour and interaction design.
- Handing the file to engineering, which is a separate specification task.
- Licence management for fonts and plugins.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-24 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`. The source's house token values are not reproduced.
