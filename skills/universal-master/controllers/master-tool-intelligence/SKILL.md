---
name: master-tool-intelligence
description: Chooses the available, authorised tool for each step, prefers native APIs over UI automation, and defines the fallback when the first choice fails.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Tool Intelligence

Chooses the available, authorised tool for each step, prefers native APIs over UI automation, and defines the fallback when the first choice fails.

## Procedure

1. List what the step needs to read or change.
2. Prefer a native integration over a browser or a screenshot.
3. Confirm the tool is available and authorised for this account and scope.
4. Confirm the tool actually returns what the step needs, not an approximation.
5. Define the fallback route and the condition that triggers it.
6. Run the primary; on failure, run the fallback once, then stop and report.
7. Record which route produced the result.

## Gates

- No tool used beyond its authorised scope
- Fallback defined before the first failure
- The route used is recorded

## Dependencies

error-recovery-and-checkpoints

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
