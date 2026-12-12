---
name: colour-and-contrast
description: Colour systems, accessible contrast thresholds and the difference between a palette that looks good and one that works.
type: knowledge
metadata:
  version: "1.0.0"
  maturity: "L1"
---

# Colour And Contrast

## Contrast thresholds (WCAG 2.2)

| Content | AA | AAA |
|---|---|---|
| Normal text | 4.5:1 | 7:1 |
| Large text (18.66px bold or 24px) | 3:1 | 4.5:1 |
| UI components and graphics | 3:1 | not defined |

Compute with unrounded luminance values; round only for display. Use the bundled `accessibility-contrast-check` skill and its script rather than judging by eye.

## Building a palette

- One neutral ramp, one accent, one semantic set (success, warning, danger). Everything else is a tint of these.
- Check each text/background pair in both directions and in both themes.
- Never use colour alone to carry meaning; pair it with text, shape or position.

## Common failures

- Grey placeholder text at 3:1 used as body copy.
- Disabled states that become unreadable rather than merely muted.
- Brand colours used for text without a contrast check.
- Gradients behind text, tested at the lightest point only.

## Using this module

This is knowledge, not an executable procedure. It supports the domain skills that reference it. Where a procedure is needed, use the skill, not this page.

## Sources

Compiled from freely available public material and general professional practice; specific claims are attributed in the domain skills that cite this module. Verify any standard before relying on a threshold.
