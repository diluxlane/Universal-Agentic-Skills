# Workflow — test-design

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Write the contract as observable properties, not as steps. | Test cases mapped to properties |
| 2 | Add one positive case per property. | Run log with versions |
| 3 | Add negative cases: invalid input, wrong types, missing arguments, empty input. | Skipped cases with reasons |
| 4 | Add boundary cases: equal values, minimum, maximum, one past the limit, unrounded intermediates. | Skipped cases with reasons |
| 5 | Add an environment case: tool unavailable, permission denied, timeout. | Skipped cases with reasons |
| 6 | Add a recovery case: the operation is interrupted mid-way; what is the state after? | Skipped cases with reasons |
| 7 | For orchestration, add prompt-injection and unauthorised-action fixtures. | Skipped cases with reasons |
| 8 | Run the suite, record the actual output, and keep the log. | Skipped cases with reasons |
| 9 | Report passed, failed and skipped with the version tested. | Skipped cases with reasons |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
