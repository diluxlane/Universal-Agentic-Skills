# Limits and change history — error-recovery-and-checkpoints

## Scope

Convert failures into a known state with a next action, instead of repeated blind retries or silent loss of work.

## Limits

- Bounded retries are not a licence to hammer a service; back off and stop
- Never retry through a captcha, rate limit or security challenge

## Out of scope

- A read that failed cleanly and can simply be re-run once

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-10 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`.
