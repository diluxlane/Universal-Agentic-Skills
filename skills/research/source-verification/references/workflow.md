# Workflow — source-verification

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Identify the canonical source and the authority behind it. | Provenance record per source |
| 2 | Pin the exact version, commit or date read. | Licence classification |
| 3 | Read the licence text at that revision, not a badge or a summary. | Required credit lines |
| 4 | Check asset licences separately from code licences; media is often excluded. | Required credit lines |
| 5 | Classify the use: original, summary, adaptation, link, bundled asset. | Required credit lines |
| 6 | Record the obligations: attribution, notice, share-alike, source offer. | Required credit lines |
| 7 | If terms are unknown, conflicting or incompatible: link only, or hold. | Required credit lines |
| 8 | Write the credit line exactly as the licence requires. | Required credit lines |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
