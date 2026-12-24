# Limits and change history — source-first-security-audit

## Scope

Review code you own or are authorized to review, and report boundary failures with a source trace and an independent check.

## Limits

- Source reading cannot prove runtime behaviour.
- Large audits need many reviewers and a coverage ledger, or they sample silently.
- A clean report describes what was read, not what is safe.
- Reproduction needs a sandbox and explicit authorization.

## Out of scope

- Testing live or third-party systems.
- Running exploits against anything the reviewer does not own.
- Compliance certification.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-24 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`.
