---
name: master-strategic-planning
description: Plans a complex deliverable as milestones with dependencies, risks and a critical path, sized to the time and budget actually available.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Strategic Planning

Plans a complex deliverable as milestones with dependencies, risks and a critical path, sized to the time and budget actually available.

## Procedure

1. Decompose the deliverable into milestones that each produce something inspectable.
2. Order by dependency, not by preference.
3. Identify the critical path and the first place it can slip.
4. Name the risks with the smallest early test that would reveal each.
5. Set a budget per milestone: time, calls, retries.
6. Decide what gets cut if time runs short, before it runs short.
7. Re-plan after each real result rather than at the end.

## Gates

- Every milestone has an inspectable output
- The cut list exists before it is needed
- Re-planning is triggered by evidence

## Dependencies

master-universal-orchestrator

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
