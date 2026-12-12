---
name: deep-research-method
description: Answer a research question from primary sources with recency checks, disagreement handling and an explicit confidence statement. Use for comparisons, recommendations and any 'what is the current state' question.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "research"
  permission_class: "R1"
---

# Deep Research Method

Produce a research answer someone can act on, with the evidence trail intact.

## When to use

- The question is comparative, current, or contested
- A decision depends on the answer
- The topic may have changed since training

## When not to use

- A stable definitional fact
- A question only the user can answer

## Inputs

- The question and what it is for
- Any constraints: region, budget, date

## Prerequisites and tools

- Tools: `web_search`, `web_fetch`
- Permission class: R1
- Requires: source-verification

## Procedure

1. Restate the question as the decision it serves.
2. Decompose into the three to six sub-facts that decide it.
3. For each sub-fact, find the source that owns it: the vendor, the standard body, the primary document.
4. Prefer primary over commentary; where only commentary exists, say so.
5. Check recency explicitly for anything with a version, price or policy.
6. Record where sources disagree, and why (date, edition, region).
7. Synthesise into an answer with the deciding facts first, then the caveats.
8. State what would change the answer.

## Outputs

- Answer with deciding facts
- Source list with URLs and dates
- Disagreement and uncertainty notes

## Acceptance checks

- Every factual claim carries a source
- Recency was checked for anything volatile
- The answer leads with what decides the question
- Confidence is stated where evidence is thin

## Limitations

- Do not present a search snippet as if the page was read
- No source, no claim

## Sources

- W3C WCAG 2.2 — https://www.w3.org/TR/WCAG22/ — example of a normative primary source
- MDN Web Docs — https://developer.mozilla.org/ — maintained reference for platform behaviour

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
