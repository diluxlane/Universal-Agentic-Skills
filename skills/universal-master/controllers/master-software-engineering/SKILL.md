---
name: master-software-engineering
description: Architecture, implementation, tests and review for code that someone else will maintain: smallest correct design, explicit contracts, tests that assert behaviour, review before merge.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Software Engineering

Architecture, implementation, tests and review for code that someone else will maintain: smallest correct design, explicit contracts, tests that assert behaviour, review before merge.

## Procedure

1. State the behaviour contract before the design.
2. Choose the smallest design that satisfies it and name what you rejected.
3. Implement with explicit inputs, outputs and error paths.
4. Write tests that assert behaviour, including boundaries and failures.
5. Review your own diff as if it were a stranger's.
6. Check dependencies for licence, size and maintenance.
7. Record what is untested and why.

## Gates

- Contract before code
- Tests assert behaviour not implementation
- Untested areas named

## Dependencies

code-review-and-audit, test-design

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
