---
name: app-robustness-checks
description: The nine ways an AI-built app breaks, each turned into a reproducible test with a free tool - bad connection, big text, a save that is lost, dark mode, being charged twice, the back button wiping a form, a long name, a rotated screen, and a script pasted into a name field. For every one: how to reproduce it in a browser in under a minute, what passing looks like, the fix, and which build type it applies to (static site, app with a backend, community platform, store). Use before shipping any interactive build, after adding a form, checkout or account flow, and whenever a build has only ever been tested on the happy path on a laptop.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "quality-assurance"
  permission_class: "R0-R1"
---

# App robustness checks

The happy path is the demo; these nine are the product. Every one is reproducible in a normal browser with no paid tool and no account, and every one has shipped on a site that looked finished.

## When to use

- Before shipping any interactive build, and again after adding a form, a checkout or an account flow.
- When a build has only been tested on one laptop, at one zoom level, on one network.
- When a client reports "it lost my work" or "it charged me twice".

## When not to use

- As a substitute for a test suite: once a check passes by hand, `engineering/test-design` turns it into a repeatable case.
- Security testing of the injection and access-control kind: use `defensive-security/vibe-coded-app-audit`.
- Load, stress and penetration testing, which need their own tools and permission.

## Inputs

- The deployed URL and, for the money items, a test-mode account with the payment provider.
- A real phone, or at minimum device emulation at 320px and in landscape.
- Two test accounts where the flow has users.

## Prerequisites and tools

- Browser DevTools: Network throttling and offline, Rendering > emulate `prefers-color-scheme`, device toolbar.
- The OS font-size and rotation controls on a phone, and a free axe DevTools extension for the accessibility-adjacent checks.
- Permission class R0-R1: reading and submitting your own test data only.

## Procedure

1. **Bad connection.** Throttle to Slow 3G, then Offline; submit. *Passing:* the button disables in flight, a plain error with retry appears, nothing is written twice, a local draft survives. *Fix:* disable on submit, an idempotency key per write, show the server's answer, keep a draft.
2. **Big text.** Browser zoom 200%, phone font size at maximum, then read every screen at 320px. *Passing:* text reflows, nothing overlaps or clips, no horizontal scroll for body content. *Fix:* rem/em sizes, min-height instead of height, `min-width: 0` on flex children, test the longest real string.
3. **Save is lost.** Fill a long form halfway, refresh; fill it, close the tab, return; fill it and submit offline. *Passing:* the draft is restored, or the page warns before unloading, and the submitted state is unambiguous. *Fix:* autosave to local or session storage, restore on load, clear on success, a `beforeunload` warning while dirty.
4. **Dark mode.** Emulate `prefers-color-scheme: dark`, then set the phone to dark and reload. *Passing:* both schemes readable, controls themed, logos legible, focus rings visible in both, no flash of the wrong theme. *Fix:* colour tokens per scheme, `color-scheme` on the root, and check the modal, dropdown and error state.
5. **Charged twice.** Double-click Pay; pay, go back, pay again; refresh the confirmation; replay the provider's webhook in test mode. *Passing:* one charge, one order, one email, an idempotent confirmation page. *Fix:* an idempotency key per checkout attempt, button disabled after the first click, webhook keyed on the event id, order created server-side.
6. **Back wipes it.** Fill a multi-step flow, press Back, then Forward; press Back twice and navigate in again. *Passing:* state survives or is deliberately restored, and the cart badge still matches. *Fix:* state in the URL or storage, restore on mount, never rely on the browser's form cache.
7. **Long name.** Enter a 120-character name, a long email, a long unbroken word and a wide-script name; then look at every surface: nav, card, table, invoice, email, PDF, admin list. *Passing:* truncation or wrap, no overflow, full value still reachable. *Fix:* `overflow-wrap`, ellipsis with a max width, `min-width: 0`, an input max length that matches the column.
8. **Rotate.** Rotate a real phone; resize to 320x568 and 568x320; open a modal in landscape. *Passing:* the layout adapts, everything reachable, the modal closable, nothing behind a notch. *Fix:* `dvh` not `vh`, media queries for short-and-wide, safe-area insets.
9. **Script in a name.** Enter `<script>alert(1)</script>`, then `"><img src=x onerror=alert(1)>`, then `' OR 1=1--`, then an emoji and a right-to-left override; check the page, the admin list, the CSV export, the email and any generated PDF. *Passing:* rendered as text everywhere, no alert, no SQL error, exports still open. *Fix:* escape on output, sanitise rendered HTML, cap input length, and check the admin and export paths specifically.

## Outputs

- PASS / FAIL / UNTESTED per item, with the exact input used.
- The fix for each FAIL, and the input that re-proves it after the fix.

## Acceptance checks

- All nine have a result; anything not run is UNTESTED, never assumed passing.
- Each FAIL is re-tested with the same input after the fix.
- The phone pass was done on a real device or emulation at 320px, not only on a desktop at 1440px.

## Limitations

- Nine failure modes, not all of them. Upload failures, deleted content that lingers in a cache, and a long comment in a narrow card belong in a project-specific pass.
- A check proves the tested path; it does not prove the flow under load or across browsers.
- The money item needs test keys and a provider that supports webhook replay.

## Sources

- The nine-item list: Lincoln Devine, "9 ways your vibe coded app breaks" (TikTok), collected 2026-12-29. The list is used as an index; every reproduction step, pass condition and fix here is original.
