# Maturity

A level is a claim about evidence, not about effort.

| Level | Meaning | In this repository |
|---|---|---|
| L0 | Discovered | — |
| L1 | Knowledge verified | The fifteen knowledge modules |
| L2 | Operational: complete workflow, constraints, examples, rubric | All 51 domain skills and the controllers |
| L3 | Tested: a practical test passed with a log | `accessibility-contrast-check` (script tests), `test-design` (its own suite is the worked example) |
| L4+ | Independent review, varied tasks, reproducibility | None claimed |

## Why nothing is above L3

L4 requires varied realistic tasks; L5 requires independent review. A single agent producing and grading its own work cannot self-certify either. Saying so is the point: a library that claims mastery it cannot show is worse than one that states its level.

## Raising a level

1. Run the skill's cases from `tests/cases.md`.
2. Score with `evaluations/rubric.md`.
3. Record the log with versions and dates.
4. Update the level only if the log supports it.
5. If a test fails, lower the level. Never adjust the test to keep the level.
