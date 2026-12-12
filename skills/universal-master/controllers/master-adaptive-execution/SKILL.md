---
name: master-adaptive-execution
description: Replans after real results within the same scope and budget, and escalates instead of improvising when the scope or budget would have to change.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Adaptive Execution

Replans after real results within the same scope and budget, and escalates instead of improvising when the scope or budget would have to change.

## Procedure

1. Compare the result to the expected result and name the difference.
2. Decide: continue, adjust the method, or stop.
3. Adjust only inside the approved scope and budget.
4. If the fix needs new scope, new spending or new access, stop and ask.
5. Record the change and why it was made.
6. Re-baseline the plan after the change.

## Gates

- Scope never widened silently
- Budget respected
- Changes recorded

## Dependencies

master-strategic-planning, error-recovery-and-checkpoints

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
