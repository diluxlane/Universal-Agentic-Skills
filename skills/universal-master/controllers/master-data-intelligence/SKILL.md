---
name: master-data-intelligence
description: Validates data before analysing it, keeps calculations reproducible, and separates what the data shows from what it might mean.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Data Intelligence

Validates data before analysing it, keeps calculations reproducible, and separates what the data shows from what it might mean.

## Procedure

1. Confirm schema, types, units and missingness before any analysis.
2. State the question the analysis answers, in one sentence.
3. Choose the simplest method that answers it.
4. Compute with a script, not by hand.
5. Check the result against a rough independent estimate.
6. Separate observation from interpretation in the write-up.
7. Report the limits of the data.

## Gates

- Data validated first
- Reproducible computation
- Observation separated from interpretation

## Dependencies

csv-data-quality

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
