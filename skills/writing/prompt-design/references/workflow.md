# Workflow — prompt-design

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | State the task in one imperative sentence. | Prompt text |
| 2 | Give the minimum context that changes the output; drop the rest. | Test results on hard and empty cases |
| 3 | Define the output shape precisely: sections, length, format, tone. | Version note |
| 4 | Add the negative constraints that matter: what not to do. | Version note |
| 5 | Add the missing-information rule: ask, or state the assumption. | Version note |
| 6 | Add one worked example only if the shape is hard to describe. | Version note |
| 7 | Test on a hard case and on an empty case. | Version note |
| 8 | Revise the instruction, not the example, when it fails. | Version note |
| 9 | Version the prompt and record what changed. | Version note |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
