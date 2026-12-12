---
name: master-evidence-verification
description: Maintains the claim ledger and verifies each claim against the source that owns it before anything is reported as true.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Evidence Verification

Maintains the claim ledger and verifies each claim against the source that owns it before anything is reported as true.

## Procedure

1. List the claims that matter.
2. Name the owning source for each.
3. Read the source now; record value and timestamp.
4. Label each claim OBSERVED, REPORTED, INFERRED or UNKNOWN.
5. Replace any UNKNOWN with a question, not a guess.
6. For completion claims, read the artefact back.
7. Attach references to the report.

## Gates

- No OBSERVED without a fresh read
- Completion verified against the artefact
- Unknowns stated

## Dependencies

evidence-verification

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
