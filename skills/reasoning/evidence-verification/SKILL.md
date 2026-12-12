---
name: evidence-verification
description: Check every load-bearing claim against primary evidence before reporting, and label each claim OBSERVED, REPORTED, INFERRED or UNKNOWN. Use before any external-fact answer, completion report or hand-off.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "reasoning"
  permission_class: "R0-R1"
---

# Evidence Verification

Stop plausible-but-unverified statements from reaching a person who would act on them.

## When to use

- The answer contains facts about the world, a system, a price, a date or a person
- You are about to say work is done
- A claim came from a summary rather than a source

## When not to use

- Pure reasoning with no external claim

## Inputs

- The claims to check
- The source that owns each fact

## Prerequisites and tools

- Tools: `web_fetch`, `any`
- Permission class: R0-R1
- Requires: none

## Procedure

1. List each claim that could be wrong in a way that matters.
2. Name the source that owns each fact: the system of record, the live page, the file, the person.
3. Read that source now if the fact can change; do not rely on recall or on an earlier summary.
4. Record the observation: value, timestamp, source reference.
5. Label the claim OBSERVED, REPORTED, INFERRED or UNKNOWN.
6. For anything UNKNOWN, say so plainly instead of filling it with a plausible value.
7. For completion claims, verify the artefact exists and shows what you say it shows.
8. Attach the source reference to the claim in the report.

## Outputs

- A claim ledger
- Evidence references
- Explicit unknowns

## Acceptance checks

- No claim is labelled OBSERVED without a source read in this run
- Completion was checked against the artefact, not the tool's success message
- Unknowns are stated, not smoothed over

## Limitations

- A successful tool call is not proof the result is correct; read the result
- Do not cite a source you have not opened

## Sources

- W3C WCAG 2.2 — https://www.w3.org/TR/WCAG22/ — an example of a primary normative source rather than a summary
- Anthropic, Building effective agents — https://www.anthropic.com/research/building-effective-agents — evaluator separation

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
