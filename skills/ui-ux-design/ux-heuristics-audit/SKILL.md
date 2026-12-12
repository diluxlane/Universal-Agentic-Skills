---
name: ux-heuristics-audit
description: Audit an interface against Nielsen's ten heuristics and the UX laws that decide most calls, producing a prioritised issue list with the user consequence of each. Use before redesign, after build, or when a flow underperforms.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R1"
---

# Ux Heuristics Audit

Turn vague 'feels off' feedback into named problems with a user consequence and a fix.

## When to use

- A flow is being reviewed or redesigned
- Usability is being claimed without evidence

## When not to use

- A purely visual styling question

## Inputs

- The flow or screens
- The user's goal in that flow

## Prerequisites and tools

- Tools: `cloud_browser`
- Permission class: R1
- Requires: design-critique

## Procedure

1. Walk the flow as the user, in order, noting where you hesitate.
2. Check each heuristic in turn: system status, match to the real world, user control, consistency, error prevention, recognition over recall, efficiency, minimal design, error recovery, help.
3. Apply the laws that decide most calls: Fitts, Hick, Miller, Jakob, proximity, common region.
4. For each issue, write the user consequence in one sentence.
5. Rank by consequence and frequency, not by how easy the fix is.
6. Separate defects from taste; label taste as taste.
7. Propose the smallest fix per issue.
8. Re-check the top three after the fix.

## Outputs

- Issue list with heuristic, consequence and fix
- Ranked priorities
- Taste items marked separately

## Acceptance checks

- Every issue names a user consequence
- Issues are ranked by impact, not effort
- Taste is labelled
- The flow was walked in order

## Limitations

- Heuristics are a lens, not a test with real users
- Do not relabel aesthetic preference as a usability defect

## Sources

- Nielsen Norman Group, 10 Usability Heuristics — https://www.nngroup.com/articles/ten-usability-heuristics/ — the heuristic set
- Laws of UX — https://lawsofux.com/ — the named principles and their origins

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
