# Workflow — code-review-and-audit

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Read the change description and the intended behaviour first; state the assumption you are reviewing against. | Findings by severity with locations |
| 2 | Pass 1, correctness: input validation, error paths, off-by-one, empty and boundary cases. | Coverage statement |
| 3 | Pass 2, security: secrets, injection, path traversal, unsafe deserialisation, network destinations, permission scope. | Licence observations |
| 4 | Pass 3, data: what is stored, logged or transmitted, and for how long. | Licence observations |
| 5 | Pass 4, licensing and provenance for anything not written in this repo. | Licence observations |
| 6 | Pass 5, maintainability: naming, dead code, duplicated logic, tests that assert nothing. | Licence observations |
| 7 | Write findings as severity, file:line, what breaks, and the smallest fix. | Licence observations |
| 8 | State what you did not review, so silence is not read as approval. | Licence observations |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
