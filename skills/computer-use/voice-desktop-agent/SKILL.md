---
name: voice-desktop-agent
description: Turn a vision model into a careful hand on a desktop: one tool call carrying a small line-based command language, a line-by-line executor that stops on the first failure, an accessibility-tree path so elements are pressed by id instead of guessed coordinates, a risk-verb review before irreversible clicks, and a screenshot diff that decides whether a batch changed anything. Use when building or reviewing a computer-use agent, or when a vision model's actions need to be bounded and checkable.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "computer-use"
  permission_class: "R1-R3"
---

# Voice desktop agent: one tool, many lines, re-observe

Most computer-use agents fail in the same three places: the model emits a long free-form plan that half-executes, it guesses a coordinate and misses the button, and nothing checks whether the action did anything. This skill is the counter-design, taken from an open-source macOS agent and generalised.

## When to use

- You are building a desktop agent and need an action contract a model can follow reliably.
- A vision model keeps clicking the wrong thing, or its plans fail halfway with keys held.
- You want the model to act on named elements instead of pixels wherever the platform allows it.

## When not to use

- The task is a single API call.
- The platform gives neither a screenshot nor an accessibility tree, so the model has nothing to ground on.
- A hosted agent already covers the flow and its limits are acceptable.

## Inputs

- The platform: OS, permission model, screenshot API, accessibility API.
- The model's tool-calling format and whether it returns multi-line text reliably.
- The list of actions that must never happen without a human.

## Prerequisites and tools

- Tools: a screenshot source, an input injector, an accessibility API where available.
- Permission class: R1-R3.
- Requires: none.

## Procedure

1. Define one tool, not twenty. The model calls `computer(commands)` and the argument is a few lines of a small language: open, move, click, drag, hold, release, scroll, type, press, wait, confirm, draw, say, done.
2. Make coordinates resolution-independent: a 0-1000 grid over the screenshot, converted at execution time.
3. Run lines in order and stop at the first failure, releasing anything held. A batch that half-runs and keeps going is how desktops get wrecked.
4. Offer a by-id path. Snapshot the accessibility tree of the focused window under a budget (depth, node count, time, line count) and let the model press an element by its id. Keep the pure traversal separate from the platform calls so the budget logic is testable without a screen.
5. Review before irreversible actions. Keep a verb list (send, delete, pay, buy, publish, submit, share, grant access, transfer) and match it against the label at word boundaries; an unlabeled button-like element needs review by default; flag Return and Command-Delete style shortcuts.
6. Verify with a diff, not a feeling. After a batch, wait for the screen to settle, take a new frame, and compare a small greyscale thumbnail of the region around the action. A quiet region proves nothing on its own; treat it as one signal, not a verdict.
7. Re-observe before the next batch, and send the results plus a context header (time, held input, recent commands, displays) so the model is not reasoning from a stale frame.
8. Keep a human interrupt that beats the agent: moving the mouse pauses a virtual batch, and a documented key stops the run.

## Outputs

- A command grammar and executor contract.
- An observation path (screenshot plus optional element tree).
- A risk gate and a verification signal per batch.

## Acceptance checks

- A failing line stops the batch and releases held input.
- The model can act on an element by id, not only by coordinate.
- Risky labels are caught at word boundaries, including inside longer labels.
- Every batch ends with a fresh observation and an honest note on what changed.

## Limitations

- Accessibility trees are slow and partial on large apps; the budget can truncate the element the model needs.
- Some apps ignore synthetic events, which forces a cursor takeover and removes the human's parallel mouse.
- A frame diff shows change, not correctness; the change can be the wrong one.
- A weak model still fails inside a good loop.

## Sources

- OpenDive, `zicojiao/opendive` — https://github.com/zicojiao/opendive — MIT; the command language, executor, accessibility snapshot, risk verbs and frame diff are read from its source (2026-12-24).
- Apple accessibility API reference — https://developer.apple.com/documentation/applicationservices/axuielement — element attributes and actions.

See `references/` for the command grammar, and `LIMITS.md` for scope and change history.
