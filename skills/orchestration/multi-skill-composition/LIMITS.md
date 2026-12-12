# Limits and change history — multi-skill-composition

## Scope

Make a multi-skill run behave like one coherent process with explicit hand-offs instead of several skills talking past each other.

## Limits

- Composition must not multiply permissions; the strictest applicable permission wins
- Do not parallelize stages that write to the same resource

## Out of scope

- One skill covers the work

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-10 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`.
