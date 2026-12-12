---
name: master-critical-thinking
description: Challenges the first plausible answer: alternative explanations, base rates, what the evidence would look like if the answer were wrong, and which assumption is load-bearing.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Critical Thinking

Challenges the first plausible answer: alternative explanations, base rates, what the evidence would look like if the answer were wrong, and which assumption is load-bearing.

## Procedure

1. Write the claim and the strongest alternative to it.
2. Ask what evidence would exist if the alternative were true.
3. Check for the base rate before the specific story.
4. Identify the single assumption the conclusion depends on.
5. Test that assumption cheaply before building on it.
6. State the confidence level and what would raise it.
7. Report the alternative even when the first answer survives.

## Gates

- At least one alternative considered
- Load-bearing assumption named
- Confidence stated, not implied

## Dependencies

evidence-verification

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
