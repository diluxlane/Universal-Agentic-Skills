# Limits and change history — vibe-coded-app-audit

## Scope

Audit an AI-built application, deployed or not, and report findings with a proof for the serious ones.

## Limits

- Read-only against live systems; no state-changing requests without explicit authorisation.
- A finding is a suspicion until a request or a code path demonstrates the impact.
- Scores are for communication, not risk measurement.
- The audit is only as good as the scope: a partial review says so in the report.

## Out of scope

- Offensive testing of systems you do not own or have written permission to test.
- Infrastructure and account-level review beyond what the deployment exposes.
- Fixing the findings inside the same pass; fixes are a separate change with their own review.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-29 | Initial public package. Method merged from five public sources and rewritten; de-identified and re-scoped. |

## Provenance

Derived from an internal skill that merged five public sources. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`.
