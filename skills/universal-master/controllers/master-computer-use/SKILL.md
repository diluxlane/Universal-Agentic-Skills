---
name: master-computer-use
description: Operates an interface with read-before-act, verified state changes and human pacing, and stops on any security challenge.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "controller"
  permission_class: "R0-R3"
---

# Computer Use

Operates an interface with read-before-act, verified state changes and human pacing, and stops on any security challenge.

## Procedure

1. Read the current page state.
2. Identify the control by what it says, not by position.
3. Act with a real user action; wait for the specific state change it should cause.
4. Read the result before the next step.
5. Check the final state on the page, not the tool's exit code.
6. On captcha, rate limit or challenge: stop and report.
7. Log the action sequence for audit.

## Gates

- No action from memory
- State change verified each step
- Security challenge never bypassed

## Dependencies

human-paced-computer-use

## Hand-off

This controller owns one function. It returns a result and an evidence note to `universal-master`, which owns the run report. It does not report to a person directly.

## Limits

- A controller is a policy, not a runtime; it cannot act on its own.
- Its gates are checks on evidence, not on intent.
- It inherits the host's permission model and cannot widen it.
