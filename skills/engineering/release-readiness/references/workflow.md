# Workflow — release-readiness

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Freeze the candidate and record its exact identifier. | Gate results per check |
| 2 | Re-run the automated gates: schema, tests, link check, secret scan, identifier scan. | Candidate identifier |
| 3 | Do a manual pass for the things scanners miss: names, places, screenshots, sample data, comments. | Approval request text |
| 4 | Confirm licence and credits are complete for everything included. | Read-back evidence |
| 5 | Confirm the audience and visibility match what was approved, not what is convenient. | Read-back evidence |
| 6 | Confirm the rollback: how to withdraw, and what cannot be withdrawn. | Read-back evidence |
| 7 | Ask for approval with the identifier, the gate results and the known limitations. | Read-back evidence |
| 8 | After release, read back what the audience actually sees. | Read-back evidence |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
