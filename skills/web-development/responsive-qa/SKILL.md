---
name: responsive-qa
description: Verify a page at real breakpoints, with real content, on the states that usually break: long text, empty states, images missing, keyboard-only use and slow load. Use before delivering any interface.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "web-development"
  permission_class: "R1-R2"
---

# Responsive Qa

Catch layout and interaction failures that only appear at the sizes and states real people use.

## When to use

- A page or component is about to be delivered
- A layout changed
- A report claims the design is responsive

## When not to use

- A static document with no layout

## Inputs

- The page URL or build
- The breakpoint set
- The content extremes

## Prerequisites and tools

- Tools: `cloud_browser`
- Permission class: R1-R2
- Requires: accessibility-audit

## Procedure

1. Fix the breakpoint set: 320, 375, 768, 1024, 1440 and one very wide.
2. Test with the longest realistic string in every text slot.
3. Test the empty state: no items, no image, failed request.
4. Test keyboard only: tab order, focus visibility, escape from modals.
5. Test at 200 percent zoom and with reduced motion enabled.
6. Check horizontal scroll at each breakpoint; find the element that causes it.
7. Check images for layout shift and missing alt text.
8. Record each failure with breakpoint, element and a screenshot.
9. Re-test after fixes at the same breakpoints.

## Outputs

- Breakpoint matrix with pass or fail
- Screenshots of failures
- Fix list

## Acceptance checks

- Real content, not lorem ipsum
- Keyboard path tested, not just mouse
- Empty and error states seen
- Re-test used the same breakpoints

## Limitations

- Automated screenshots do not replace looking at the rendered page
- A single device is not a responsive test

## Sources

- MDN, Responsive design — https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Responsive_Design — breakpoints and fluid layout
- web.dev, Core Web Vitals — https://web.dev/articles/vitals — what load quality means in practice

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
