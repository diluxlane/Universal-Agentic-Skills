---
name: accessibility-audit
description: Audit an interface against the WCAG 2.2 criteria that actually get missed: names and roles, focus order and visibility, keyboard traps, form labelling, error identification, target size and motion.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "accessibility"
  permission_class: "R1"
---

# Accessibility Audit

Find the accessibility failures a keyboard and screen-reader user hits first.

## When to use

- An interface is being delivered or reviewed
- An accessibility statement is being made

## When not to use

- A non-interactive artefact

## Inputs

- The page or app
- The interaction set

## Prerequisites and tools

- Tools: `cloud_browser`
- Permission class: R1
- Requires: accessibility-contrast-check

## Procedure

1. Navigate with the keyboard only: reach every control, see focus, escape every overlay.
2. Check accessible names: buttons, links, inputs, images with meaning.
3. Check landmarks and heading order; does the page make sense as an outline?
4. Check forms: labels, required state, error message association, recovery.
5. Check target size against 24x24 CSS pixels minimum.
6. Check motion and timing: pause, stop, reduced motion.
7. Check that nothing depends on colour alone.
8. Record each failure against the specific WCAG criterion.
9. State clearly what was not tested, such as screen-reader output on every platform.

## Outputs

- Findings mapped to WCAG criteria
- Keyboard walk notes
- Untested areas

## Acceptance checks

- Keyboard-only path tested end to end
- Names and roles checked, not assumed
- Findings cite criteria
- Untested scope stated

## Limitations

- Automated tools catch a minority of failures
- An audit is not a conformance certification

## Sources

- W3C, WCAG 2.2 — https://www.w3.org/TR/WCAG22/ — the normative success criteria
- WAI, Easy Checks — https://www.w3.org/WAI/test-evaluate/easy-checks/ — a practical first-pass method

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
