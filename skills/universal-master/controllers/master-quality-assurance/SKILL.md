---
name: master-quality-assurance
description: Defines acceptance criteria before the work, checks them after, and blocks delivery on a failed critical gate rather than explaining it away.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Quality Assurance

Defines acceptance criteria before the work, checks them after, and blocks delivery on a failed critical gate rather than explaining it away.

## Procedure

1. Write acceptance criteria as observable checks before starting.
2. Assign each check to someone who did not build the thing.
3. Run the checks and record actual output.
4. Classify failures: critical, major, cosmetic.
5. Block delivery on any critical failure.
6. Fix inside scope; report what stays broken.
7. Re-run the full check set after fixes.

## Gates

- Criteria written first
- Critical failure blocks delivery
- Re-run after fixes

## Dependencies

test-design, evaluation-and-maturity

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
