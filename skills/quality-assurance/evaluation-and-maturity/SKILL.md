---
name: evaluation-and-maturity
description: Assign a maturity level to a skill from evidence, run the evaluation rubric, and keep the level honest: documentation alone never earns operational status.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "quality-assurance"
  permission_class: "R0-R2"
---

# Evaluation And Maturity

Make maturity a measurement rather than a marketing claim.

## When to use

- A skill is being published or updated
- A quality claim is being made about a capability

## When not to use

- An internal note that makes no capability claim

## Inputs

- The skill package
- Its test results
- The rubric

## Prerequisites and tools

- Tools: `python3`
- Permission class: R0-R2
- Requires: test-design, evidence-verification

## Procedure

1. Set the level from evidence: L0 discovered, L1 knowledge, L2 operational, L3 tested, L4 professional, L5 validated, L6 advanced, L7 master.
2. Require a complete workflow, constraints, examples and rubric for L2.
3. Require an actual passing test with a log for L3.
4. Score correctness, completeness, quality, constraint compliance, reproducibility and honesty from 0 to 4.
5. Pass requires average 3 or more, no zero, and all privacy, safety, licence and permission gates passed.
6. Record sample size, versions and variance; never present one trial as a result.
7. Downgrade the level when a test fails; do not adjust the test to keep the level.
8. Keep the log with the skill so the level can be re-checked.

## Outputs

- Maturity level with evidence
- Rubric scores
- Test log reference

## Acceptance checks

- Every level cites evidence
- No level without a log above L2
- Failures lower the level
- Versions and dates recorded

## Limitations

- L5 and above need independent review, which a single agent cannot self-certify
- One test never establishes mastery

## Sources

- W3C, WCAG 2.2 — https://www.w3.org/TR/WCAG22/ — example of a normative rubric with testable criteria
- Anthropic, Building effective agents — https://www.anthropic.com/research/building-effective-agents — evaluator separation from producer

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
