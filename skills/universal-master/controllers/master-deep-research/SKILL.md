---
name: master-deep-research
description: Runs an evidence-first research loop: decompose, find the owning source, read it, record it, check recency, and synthesise with uncertainty stated.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Deep Research

Runs an evidence-first research loop: decompose, find the owning source, read it, record it, check recency, and synthesise with uncertainty stated.

## Procedure

1. Decompose the question into the sub-facts that decide it.
2. For each, name the source that owns the fact.
3. Read the source; do not rely on the search snippet.
4. Record value, date and URL as you go.
5. Check recency for anything volatile.
6. Note disagreements between sources and their cause.
7. Synthesise deciding facts first, caveats second, and state what would change the answer.

## Gates

- Every claim has a URL read in this run
- Recency checked for volatile facts
- Uncertainty stated

## Dependencies

deep-research-method, source-verification

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
