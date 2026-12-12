---
name: master-continuous-improvement
description: Turns evaluation failures into versioned, approved changes, and refuses to let a skill improve itself silently.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Continuous Improvement

Turns evaluation failures into versioned, approved changes, and refuses to let a skill improve itself silently.

## Procedure

1. Collect failures from the evaluation log, not from impressions.
2. Group them by cause: instruction gap, missing example, wrong boundary, missing tool.
3. Propose the smallest change that addresses the cause.
4. Get approval for the change before applying it.
5. Version the change and record what it was meant to fix.
6. Re-run the failing cases and the full suite.
7. Revert if the suite regresses.

## Gates

- Changes trace to a logged failure
- Approval before applying
- Re-run before claiming improvement

## Dependencies

evaluation-and-maturity

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
