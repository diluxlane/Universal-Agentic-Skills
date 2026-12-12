# Workflow — task-contract

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Restate the goal in one sentence in your own words. | A contract of at most 12 lines |
| 2 | List the deliverables with their exact form (message, file, page, commit). | A done-check list that maps to evidence |
| 3 | List what is explicitly out of scope, including near-misses a reasonable person might expect. | A done-check list that maps to evidence |
| 4 | State the definition of done as observable checks, not adjectives. | A done-check list that maps to evidence |
| 5 | Name the permissions and accounts the work will touch, and the ones it will not. | A done-check list that maps to evidence |
| 6 | Record reversible defaults you are choosing where the request is silent. | A done-check list that maps to evidence |
| 7 | Put the one open question that materially changes the work at the end, and continue everything the answer does not block. | A done-check list that maps to evidence |
| 8 | Re-read the contract before delivery and mark each line met, partial or missed. | A done-check list that maps to evidence |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
