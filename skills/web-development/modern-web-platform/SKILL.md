---
name: modern-web-platform
description: Choose current platform features instead of polyfills or libraries: container queries, :has(), subgrid, view transitions, popover, dialog and modern image formats, with a baseline check before use.
metadata:
  version: "1.0.0"
  maturity: "L1"
  category: "web-development"
  permission_class: "R1"
---

# Modern Web Platform

Use the platform where it is now safe, and know exactly where it is not.

## When to use

- A layout or interaction pattern needs a library by default
- A compatibility question decides the approach

## When not to use

- A legacy target the person has explicitly stated

## Inputs

- The browser baseline required
- The feature under consideration

## Prerequisites and tools

- Tools: `web_fetch`
- Permission class: R1
- Requires: none

## Procedure

1. State the baseline: which browsers and versions must work.
2. Check the feature on a compatibility source, with the date of the check.
3. Check for a graceful degradation path without JavaScript.
4. Prefer the platform feature when the fallback is acceptable.
5. Write the smallest demo that proves it works in the target browsers.
6. Record the decision and the reason in the project notes.
7. Avoid features that only work in one engine unless the target allows it.

## Outputs

- Feature decision with baseline
- Fallback description
- Demo evidence

## Acceptance checks

- Baseline stated before the choice
- Compatibility checked at a known date
- Fallback exists or the choice is flagged as a hard requirement
- No claim of support beyond what was tested

## Limitations

- Compatibility data changes; recheck before relying on it
- Do not use a feature just because it is new

## Sources

- MDN Web Docs — https://developer.mozilla.org/ — feature reference and compatibility tables
- web.dev — https://web.dev/ — current guidance from the Chrome team
- Can I use — https://caniuse.com/ — support tables with dates

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
