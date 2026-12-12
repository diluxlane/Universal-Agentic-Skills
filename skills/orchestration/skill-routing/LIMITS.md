# Limits and change history — skill-routing

## Scope

Match a request to the skills that actually change the outcome, instead of running everything or nothing.

## Limits

- Routing does not grant permission; each selected skill re-checks permissions
- A requested skill that fails applicability must be reported, not run anyway

## Out of scope

- A single skill obviously covers the whole request
- The request is a direct factual answer

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-10 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`.
