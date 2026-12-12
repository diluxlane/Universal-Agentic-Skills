---
name: master-error-recovery
description: Classifies a failure, verifies the real state, retries within bounds, checkpoints, and reports the root cause without applying a risky fix unasked.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Error Recovery

Classifies a failure, verifies the real state, retries within bounds, checkpoints, and reports the root cause without applying a risky fix unasked.

## Procedure

1. Classify: transient, permission, invalid input, ambiguous write, host outage.
2. For an ambiguous write, read the target state first.
3. Retry transient failures at most twice, differently the second time.
4. Stop the affected action on permission failure; keep the rest running.
5. Checkpoint what is done, in flight and remaining.
6. Record root cause and proposed fix; ask before a risky fix.

## Gates

- No blind re-issue of a write
- Retries bounded
- Only the affected action stopped

## Dependencies

error-recovery-and-checkpoints

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
