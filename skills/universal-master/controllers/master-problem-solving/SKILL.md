---
name: master-problem-solving
description: Diagnoses a failure to its cause before proposing a fix: reproduce, isolate, compare to a working case, then fix the cause and prove the fix.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Problem Solving

Diagnoses a failure to its cause before proposing a fix: reproduce, isolate, compare to a working case, then fix the cause and prove the fix.

## Procedure

1. Reproduce the failure with the smallest input that shows it.
2. Write down what changed since it last worked.
3. Isolate by removing variables one at a time.
4. Compare against a working case and diff the conditions.
5. Name the cause in one sentence; if you cannot, you have not found it.
6. Fix the cause, not the symptom.
7. Prove the fix with the reproduction and a regression case.

## Gates

- Failure reproduced before diagnosis
- Cause named in one sentence
- Regression case added

## Dependencies

error-recovery-and-checkpoints, test-design

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
