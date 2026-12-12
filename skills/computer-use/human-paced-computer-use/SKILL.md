---
name: human-paced-computer-use
description: Operate a browser or app like a careful person: read before clicking, wait for the state change, type at a human rate, verify the result, and stop on anything that looks like a security challenge.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "computer-use"
  permission_class: "R1-R3"
---

# Human Paced Computer Use

Make interface automation reliable and non-suspicious by behaving the way a person actually does.

## When to use

- Any browser or UI operation is being driven
- An automation is being blocked or misclicking

## When not to use

- A native API covers the same operation

## Inputs

- The site and the goal
- What the page must show before the next step

## Prerequisites and tools

- Tools: `cloud_browser`
- Permission class: R1-R3
- Requires: error-recovery-and-checkpoints

## Procedure

1. Read the page state before acting; never click from memory.
2. Prefer real user actions over direct API calls to a signed-in account.
3. Wait for the specific element or text that proves the previous action landed.
4. Type at a human pace; do not paste long values into every field.
5. Keep to one tab and one flow; do not open parallel sessions on the same account.
6. Check the page after every submit; success messages lie less than tool exit codes but still need reading.
7. On a captcha, rate limit or security challenge: stop and report, never push through.
8. Record what was done, in order, so it can be audited.

## Outputs

- Action log
- Verified page state after each step
- Block reports

## Acceptance checks

- Read before every click
- State change verified, not assumed
- No security challenge bypassed
- Signed-in account not hammered

## Limitations

- Automated traffic can get an account flagged or banned
- A fresh session is not a way around a block

## Sources

- Playwright documentation — https://playwright.dev/docs/actionability — auto-waiting and actionability rules that mirror human pacing
- W3C, WebDriver — https://www.w3.org/TR/webdriver2/ — the standard these actions map to

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
