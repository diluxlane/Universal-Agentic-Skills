---
name: master-skill-discovery
description: Finds the capability for a task the agent has not done before, by searching the registry's triggers and summaries, and states the gap when nothing fits.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Skill Discovery

Finds the capability for a task the agent has not done before, by searching the registry's triggers and summaries, and states the gap when nothing fits.

## Procedure

1. Describe the task in the vocabulary the registry uses.
2. Search by trigger and by task family, not by exact wording.
3. Read the shortlisted summaries and exclusions, not just titles.
4. Check prerequisites, tools and permission class for each candidate.
5. Prefer a tested skill over an untested one with a closer name.
6. If nothing fits, say what is missing and offer the nearest safe generic workflow.
7. Record the search so the same gap is not re-searched next time.

## Gates

- No capability claimed without a registry entry
- Exclusions checked, not assumed
- Gaps reported as gaps

## Dependencies

skill-routing

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
