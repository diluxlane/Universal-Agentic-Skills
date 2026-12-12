---
name: visual-hierarchy-and-type
description: Set hierarchy with a type scale, weight and spacing that survives real content, and check it at small sizes. Covers scale ratios, line length, leading, contrast and print versus screen.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "graphic-design"
  permission_class: "R0"
---

# Visual Hierarchy And Type

Make the reading order obvious before any decoration is added.

## When to use

- A layout, poster, deck or page needs typographic structure
- Text looks flat or crowded

## When not to use

- No text in the artefact

## Inputs

- The content, at its real length
- The medium: screen or print

## Prerequisites and tools

- Tools: `any`
- Permission class: R0
- Requires: none

## Procedure

1. Fix the content hierarchy first: what must be read first, second, third.
2. Choose a scale ratio (1.125 to 1.333) and stick to it.
3. Set line length to 45-75 characters for body text.
4. Set leading relative to size and measure, not to a fixed default.
5. Use weight and space before using colour for emphasis.
6. Check the smallest size used, at real viewing distance.
7. Check the longest headline against the narrowest container.
8. For print, check bleed, ink coverage and that small type stays legible.
9. Remove one emphasis device; if nothing is lost, remove another.

## Outputs

- Type scale
- Spacing rules
- Hierarchy check at real sizes

## Acceptance checks

- One scale, applied consistently
- Line length measured in characters
- Emphasis used sparingly
- Smallest size checked in context

## Limitations

- Font licences matter; check before embedding
- A scale is a constraint, not a guarantee of taste

## Sources

- MDN, CSS font-size and line-height — https://developer.mozilla.org/en-US/docs/Web/CSS/line-height — the mechanics of leading
- Butterick's Practical Typography — https://practicaltypography.com/ — line length and scale guidance

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
