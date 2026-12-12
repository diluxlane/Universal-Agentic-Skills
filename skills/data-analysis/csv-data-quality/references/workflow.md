# Workflow — csv-data-quality

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Read the header and confirm the delimiter and encoding. | Data quality report |
| 2 | Check column count per row; find ragged rows. | Reproducible check script |
| 3 | Infer types and flag mixed-type columns. | Cleaning decisions |
| 4 | Count missing values per column and decide: drop, impute, or ask. | Cleaning decisions |
| 5 | Find duplicate rows and duplicate keys. | Cleaning decisions |
| 6 | Check numeric ranges for impossible values and units. | Cleaning decisions |
| 7 | Check date formats and time zones explicitly. | Cleaning decisions |
| 8 | Write the checks as a script so the result is reproducible. | Cleaning decisions |
| 9 | Report the checks and what was changed, before any conclusion. | Cleaning decisions |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
