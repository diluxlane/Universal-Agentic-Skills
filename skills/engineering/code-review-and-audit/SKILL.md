---
name: code-review-and-audit
description: Review code for correctness, security, licensing and maintainability with a repeatable pass order, and report findings by severity with file and line evidence. Use before merging, publishing or reusing third-party code.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "engineering"
  permission_class: "R1"
---

# Code Review And Audit

Find the defects that matter, in a fixed order, with evidence rather than impressions.

## When to use

- Code is about to be merged, released or reused
- A dependency is being adopted
- An audit or due-diligence pass is requested

## When not to use

- Reading a file to answer one question about it

## Inputs

- The diff or tree under review
- The intended behaviour
- Licence and provenance of any third-party code

## Prerequisites and tools

- Tools: `any`
- Permission class: R1
- Requires: test-design

## Procedure

1. Read the change description and the intended behaviour first; state the assumption you are reviewing against.
2. Pass 1, correctness: input validation, error paths, off-by-one, empty and boundary cases.
3. Pass 2, security: secrets, injection, path traversal, unsafe deserialisation, network destinations, permission scope.
4. Pass 3, data: what is stored, logged or transmitted, and for how long.
5. Pass 4, licensing and provenance for anything not written in this repo.
6. Pass 5, maintainability: naming, dead code, duplicated logic, tests that assert nothing.
7. Write findings as severity, file:line, what breaks, and the smallest fix.
8. State what you did not review, so silence is not read as approval.

## Outputs

- Findings by severity with locations
- Coverage statement
- Licence observations

## Acceptance checks

- Every finding has a location and a failure mode
- Error and empty paths were actually traced
- Third-party code was licence-checked
- Unreviewed areas are named

## Limitations

- A review is not a proof of correctness
- Do not execute untrusted code to test it

## Sources

- GitHub push protection — https://docs.github.com/en/code-security/concepts/secret-security/push-protection — secret scanning limits and why manual review still matters
- OWASP Top Ten — https://owasp.org/www-project-top-ten/ — the classes of defect this pass order targets

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
