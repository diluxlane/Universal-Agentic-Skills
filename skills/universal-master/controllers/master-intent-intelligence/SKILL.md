---
name: master-intent-intelligence
description: Turns an ambiguous or multi-part request into an explicit set of goals, constraints and unknowns, and decides what must be asked versus assumed.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Intent Intelligence

Turns an ambiguous or multi-part request into an explicit set of goals, constraints and unknowns, and decides what must be asked versus assumed.

## Procedure

1. Split the request into its separate asks; number them.
2. For each ask, name the deliverable, the audience and what would make it wrong.
3. Identify the load-bearing gaps: the ones where a wrong guess changes the outcome.
4. Fill each gap from context, memory or the environment before asking.
5. Ask only the gaps that remain, in one message, with your pick when the evidence supports one.
6. Continue the work the open question does not block.
7. Record every assumption you made so it can be corrected later.

## Gates

- No load-bearing detail invented
- Questions are few and answerable
- Assumptions are visible in the report

## Dependencies

task-contract

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
