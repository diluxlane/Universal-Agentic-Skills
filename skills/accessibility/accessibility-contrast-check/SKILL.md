---
name: accessibility-contrast-check
description: Compute the WCAG 2.2 contrast ratio between two hex colours and report AA and AAA results for normal and large text. Ships with a tested script; use it instead of eyeballing contrast.
metadata:
  version: "1.0.0"
  maturity: "L3"
  category: "accessibility"
  permission_class: "R2"
---

# Accessibility Contrast Check

Give an exact, reproducible contrast result rather than an impression.

## When to use

- Text or UI colour pair is being chosen or reviewed
- An accessibility claim is being made

## When not to use

- No colour pair is involved

## Inputs

- Foreground hex (3 or 6 digits, optional leading #)
- Background hex

## Prerequisites and tools

- Tools: `python3`
- Permission class: R2
- Requires: none

## Procedure

1. Validate both inputs as hex; reject anything else with a clear message.
2. Convert to relative luminance using the WCAG formula with sRGB linearisation.
3. Compute the ratio with unrounded values; round only for display.
4. Compare against 4.5:1 for normal text, 3:1 for large text and UI components.
5. Compare against 7:1 and 4.5:1 for AAA normal and large text.
6. Report both orders of the pair, since ratio is symmetric but the roles are not.
7. State that contrast alone is not WCAG conformance.
8. Run the bundled tests after any change to the script.

## Outputs

- Ratio to two decimals
- Pass or fail per level
- Input echo for reproducibility

## Acceptance checks

- Inputs validated before computation
- Unrounded values used for the decision
- Both AA and AAA reported
- Scope limitation stated

## Limitations

- Contrast is one success criterion, not conformance
- Gradients and images behind text need a separate check

## Sources

- W3C, WCAG 2.2 contrast minimum — https://www.w3.org/TR/WCAG22/#contrast-minimum — normative thresholds
- W3C, WCAG 2.2 non-text contrast — https://www.w3.org/TR/WCAG22/#non-text-contrast — 3:1 for UI components

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
