# Workflow — error-recovery-and-checkpoints

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Classify the failure: transient, permission, invalid input, ambiguous write, or host outage. | Failure classification |
| 2 | For an ambiguous write, read the target state before doing anything else; do not re-issue blind. | Verified post-failure state |
| 3 | Transient: retry at most twice, with a different approach on the second attempt. | Checkpoint record |
| 4 | Permission: stop that action, keep the rest of the run, and report the exact denial. | Root cause note |
| 5 | Invalid input: fix the input, never the check. | Root cause note |
| 6 | Checkpoint: write down what is done, what is in flight and what remains. | Root cause note |
| 7 | On resume, verify in-flight items first, then continue from the checkpoint. | Root cause note |
| 8 | Record the root cause and the proposed fix; do not apply a risky fix without approval. | Root cause note |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
