# Workflow — modern-web-platform

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | State the baseline: which browsers and versions must work. | Feature decision with baseline |
| 2 | Check the feature on a compatibility source, with the date of the check. | Fallback description |
| 3 | Check for a graceful degradation path without JavaScript. | Demo evidence |
| 4 | Prefer the platform feature when the fallback is acceptable. | Demo evidence |
| 5 | Write the smallest demo that proves it works in the target browsers. | Demo evidence |
| 6 | Record the decision and the reason in the project notes. | Demo evidence |
| 7 | Avoid features that only work in one engine unless the target allows it. | Demo evidence |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
