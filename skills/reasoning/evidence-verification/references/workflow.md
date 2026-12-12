# Workflow — evidence-verification

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | List each claim that could be wrong in a way that matters. | A claim ledger |
| 2 | Name the source that owns each fact: the system of record, the live page, the file, the person. | Evidence references |
| 3 | Read that source now if the fact can change; do not rely on recall or on an earlier summary. | Explicit unknowns |
| 4 | Record the observation: value, timestamp, source reference. | Explicit unknowns |
| 5 | Label the claim OBSERVED, REPORTED, INFERRED or UNKNOWN. | Explicit unknowns |
| 6 | For anything UNKNOWN, say so plainly instead of filling it with a plausible value. | Explicit unknowns |
| 7 | For completion claims, verify the artefact exists and shows what you say it shows. | Explicit unknowns |
| 8 | Attach the source reference to the claim in the report. | Explicit unknowns |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
