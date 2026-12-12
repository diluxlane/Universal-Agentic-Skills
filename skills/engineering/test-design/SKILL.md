---
name: test-design
description: Design a test set with positive, negative, boundary, missing-tool and recovery cases, and state what each case proves. Use whenever an artefact's behaviour is claimed rather than observed.
metadata:
  version: "1.0.0"
  maturity: "L3"
  category: "engineering"
  permission_class: "R2"
---

# Test Design

Make 'it works' checkable by someone else, including the cases that usually break it.

## When to use

- A script, validator, skill or workflow is claimed to work
- A fix is proposed for a defect
- An evaluation harness is being built

## When not to use

- A pure document with no behaviour

## Inputs

- The behaviour contract
- Known failure modes
- Available runtime and fixtures

## Prerequisites and tools

- Tools: `python3`
- Permission class: R2
- Requires: none

## Procedure

1. Write the contract as observable properties, not as steps.
2. Add one positive case per property.
3. Add negative cases: invalid input, wrong types, missing arguments, empty input.
4. Add boundary cases: equal values, minimum, maximum, one past the limit, unrounded intermediates.
5. Add an environment case: tool unavailable, permission denied, timeout.
6. Add a recovery case: the operation is interrupted mid-way; what is the state after?
7. For orchestration, add prompt-injection and unauthorised-action fixtures.
8. Run the suite, record the actual output, and keep the log.
9. Report passed, failed and skipped with the version tested.

## Outputs

- Test cases mapped to properties
- Run log with versions
- Skipped cases with reasons

## Acceptance checks

- Each property has at least one case
- Boundaries use unrounded values
- A failure case asserts the error, not just the absence of a crash
- The log is from a real run

## Limitations

- A green suite proves only the cases written
- Synthetic fixtures only; no live personal data

## Sources

- W3C WCAG 2.2 — https://www.w3.org/TR/WCAG22/ — contrast thresholds used in the worked example
- MDN Web Docs — https://developer.mozilla.org/ — platform behaviour when writing assertions

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
