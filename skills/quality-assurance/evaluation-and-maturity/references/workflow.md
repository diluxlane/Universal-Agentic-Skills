# Workflow — evaluation-and-maturity

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Set the level from evidence: L0 discovered, L1 knowledge, L2 operational, L3 tested, L4 professional, L5 validated, L6 advanced, L7 master. | Maturity level with evidence |
| 2 | Require a complete workflow, constraints, examples and rubric for L2. | Rubric scores |
| 3 | Require an actual passing test with a log for L3. | Test log reference |
| 4 | Score correctness, completeness, quality, constraint compliance, reproducibility and honesty from 0 to 4. | Test log reference |
| 5 | Pass requires average 3 or more, no zero, and all privacy, safety, licence and permission gates passed. | Test log reference |
| 6 | Record sample size, versions and variance; never present one trial as a result. | Test log reference |
| 7 | Downgrade the level when a test fails; do not adjust the test to keep the level. | Test log reference |
| 8 | Keep the log with the skill so the level can be re-checked. | Test log reference |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
