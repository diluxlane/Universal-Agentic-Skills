---
name: master-universal-orchestrator
description: Owns end-to-end state for any task: normalize, choose a mode, route, plan, run, verify and report, with the task contract and the evidence ledger as its two artefacts.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Universal Orchestrator

Owns end-to-end state for any task: normalize, choose a mode, route, plan, run, verify and report, with the task contract and the evidence ledger as its two artefacts.

## Procedure

1. Normalize the request into goal, deliverable, constraints, permissions, unknowns and acceptance criteria.
2. Choose the mode: ANSWER, RESEARCH, WORK or BLOCKED, at the lowest sufficient complexity.
3. Select skills through the routing policy and cap the shortlist at five.
4. Write the task contract and the plan with inputs, outputs, dependencies, permissions and rollback.
5. Run permitted steps, checkpointing state after each irreversible action.
6. Verify against acceptance criteria using a check the producing step did not write.
7. Report VERIFIED, PARTIAL or BLOCKED with evidence, assumptions and limits.

## Gates

- No step runs without a stated permission class
- Every completion claim maps to an artefact read back
- A BLOCKED outcome names the exact missing thing

## Dependencies

skill-routing, multi-skill-composition, evidence-verification

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
