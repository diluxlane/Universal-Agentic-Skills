---
name: master-multi-skill-composition
description: Builds one ordered pipeline out of several skills, with named hand-off artefacts, conflict resolution and a single consolidated report.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Multi-Skill Composition

Builds one ordered pipeline out of several skills, with named hand-off artefacts, conflict resolution and a single consolidated report.

## Procedure

1. List the selected skills in execution order with their outputs.
2. Name the artefact passed at each boundary.
3. Resolve instruction conflicts by host rules, then user authorisation, then task constraints, then skill text.
4. Assign verification to a stage that did not produce the artefact.
5. Parallelize only stages with no shared input or output resource.
6. Set the abort condition and the partial result to report.
7. Close with one report covering the whole pipeline.

## Gates

- Every boundary has an artefact
- No stage verifies itself
- One report, not many

## Dependencies

skill-routing, evidence-verification

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
