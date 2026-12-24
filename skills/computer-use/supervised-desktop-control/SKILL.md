---
name: supervised-desktop-control
description: Drive a real desktop (Windows, Linux X11 or Wayland, macOS) from an agent with a human able to stop it instantly and approve anything destructive. Use when the work is outside a browser, when the agent runs on the user's own machine, or when you need the safety properties a hosted desktop agent hides from you.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "computer-use"
  permission_class: "R1-R3"
---

# Supervised desktop control

A desktop agent is four problems at once: the model has to see the screen, act on it, a person has to be able to stop it mid-gesture, and a destructive click has to wait for a human. Handle those four and the rest is plumbing.

This skill states the contract to demand from any desktop-control runtime, and the mechanisms one open-source implementation uses to meet it. The mechanisms are the reusable part; the tool is the evidence that they can be built.

## When to use

- The task lives in a native app, a file manager, a settings panel or a game, not a page.
- The agent runs on the user's own machine and the data must not leave it.
- You are choosing or evaluating a desktop agent and need to know what safety questions to ask.

## When not to use

- The work is reachable through an API or a web page; a browser or HTTP call is cheaper and safer.
- Nobody can be present for the session and the task involves sends, payments, deletes or permission changes.
- The user has not granted the agent control of that machine for that task.

## Inputs

- The task, written as an observable end state ("the invoice PDF is in the invoices folder"), not a sequence of clicks.
- The machine, the OS, and who else uses it during the session.
- The model or models available, and whether an API key or a local model is acceptable.

## Prerequisites and tools

- Tools: a desktop-control runtime with a local stop, plus a screenshot or accessibility source.
- Permission class: R1-R3 (read the screen, then act, then confirm).
- Requires: none.

## Procedure

1. Agree the end state and the actions that must never happen unattended: send, delete, pay, publish, grant access, change a password.
2. Establish observation. Capture a frame with the agent's own overlay excluded, so the model never sees its own chrome or the approval card it is waiting on.
3. Establish the stop. A physical mouse move past a deadband or any key press must pause the run and release every held key; a stop control must acknowledge in milliseconds, not seconds.
4. Establish the approval gate. Risky steps pause until a person clicks Confirm locally. A remote caller or a synthetic event must not be able to approve it, and where the platform cannot prove the input's physical origin the gate must fail closed.
5. Act one step at a time: observe, act, observe. Treat "the click was dispatched" as one fact and "the screen changed as intended" as a different one. Keep a per-step record of proposal, dispatch, settlement and verification.
6. Cap held input. Any key or button held needs a maximum hold time and an unconditional release path.
7. Re-observe before the next step. If the screen did not change as expected, stop and report rather than pressing again.
8. Hand back with what was done, what was verified, and what was left for a human.

## Outputs

- A completed end state, or a precise statement of where it stopped.
- A step record: action, expected effect, observed effect, verification.
- A list of steps that needed human confirmation.

## Acceptance checks

- No destructive action happened without a local human confirmation.
- Every held key was released, including on error and on interruption.
- Each step's outcome was verified on screen, not inferred from the tool's return value.
- The agent's overlay never appeared in the frames it reasoned over.

## Limitations

- Screen reading is not understanding; a correct-looking frame can hide a modal that blocks input.
- Approval fatigue is real: a gate that fires too often gets clicked without reading.
- Mixed-DPI multi-monitor setups break coordinate assumptions; verify on the target machine.
- Unattended destructive work is out of scope; that needs a different design.

## Sources

- DeskDive, `lymvista/DeskDive` — https://github.com/lymvista/DeskDive — MIT OR Apache-2.0; the architecture, confirmation gate, bounded hold and overlay exclusion described here are read from its source and docs (2026-12-24).

See `references/` for the safety checklist, and `LIMITS.md` for scope and change history.
