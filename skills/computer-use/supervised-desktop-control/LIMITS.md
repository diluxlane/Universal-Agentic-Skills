# Limits and change history — supervised-desktop-control

## Scope

Drive a real desktop from an agent with an instant human stop and a local approval gate for destructive steps.

## Limits

- Screen reading is not understanding; a frame can hide a blocking modal.
- Approval fatigue degrades any gate that fires too often.
- Coordinate-based actions break across DPI and monitor changes.
- Unattended destructive work is out of scope by design.

## Out of scope

- Browser-only tasks, which belong to a browser tool.
- Letting the agent approve its own risky steps.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-24 | Initial public package derived from the private library; rewritten, de-identified and re-scoped. |

## Provenance

Derived from an allowlisted source item in the private library. The public text is a rewrite, not a copy; the mapping is recorded in the private audit ledger and summarised in `CREDITS.md`.
