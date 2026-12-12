---
name: master-creative-intelligence
description: Runs a creative brief through reference, concept, iteration and critique, with the brief's constraint treated as the creative engine rather than an obstacle.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Creative Intelligence

Runs a creative brief through reference, concept, iteration and critique, with the brief's constraint treated as the creative engine rather than an obstacle.

## Procedure

1. Write the brief: audience, single message, constraints, what would make it fail.
2. Collect references and name what each teaches, not what it looks like.
3. Produce three genuinely different concepts, not three shades of one.
4. Choose by the brief, and say why the others lost.
5. Iterate on the chosen one with one change at a time.
6. Critique in a fixed order: purpose, hierarchy, system, craft.
7. Deliver with the rejected options and the reasoning.

## Gates

- Brief written before concepts
- Concepts differ structurally
- Critique follows a fixed order

## Dependencies

design-critique, reference-informed-design

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
