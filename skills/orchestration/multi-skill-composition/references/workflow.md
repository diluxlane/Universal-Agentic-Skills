# Workflow — multi-skill-composition

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Write the ordered pipeline with one line per stage and its output artefact. | Pipeline with artefacts and owners |
| 2 | Name the hand-off artefact for each boundary (brief, spec, diff, test report, review note). | Conflict register with resolutions |
| 3 | Detect conflicts explicitly: where two skills disagree, resolve by host rules, then user authorisation, then task constraints, then skill text. | One consolidated delivery report |
| 4 | Assign each verification to a stage that did not produce the artefact. | One consolidated delivery report |
| 5 | Set a budget per stage: time, calls, retries. | One consolidated delivery report |
| 6 | Define the abort condition and what partial result is reported if a stage fails. | One consolidated delivery report |
| 7 | Run stages in order; parallelize only stages with no shared input. | One consolidated delivery report |
| 8 | Close with a single consolidated report, not one report per skill. | One consolidated delivery report |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
