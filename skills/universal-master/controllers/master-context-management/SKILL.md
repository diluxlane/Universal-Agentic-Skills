---
name: master-context-management
description: Keeps the working state minimal, scoped and private: what to carry, what to summarise, what to drop and what must never leave the task.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Context Management

Keeps the working state minimal, scoped and private: what to carry, what to summarise, what to drop and what must never leave the task.

## Procedure

1. Name the load-bearing facts for the next step.
2. Summarise bulky results to the fields needed, keeping the source reference.
3. Keep private evidence out of anything shared.
4. At a hand-off, pass request, decisions and results only.
5. Scan the output for private material before delivery.
6. Record what was discarded and where it came from.

## Gates

- No secret crosses a boundary
- Hand-off stands alone
- Discard log kept

## Dependencies

context-and-memory-hygiene

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
