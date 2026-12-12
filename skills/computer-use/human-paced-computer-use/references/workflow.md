# Workflow — human-paced-computer-use

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Read the page state before acting; never click from memory. | Action log |
| 2 | Prefer real user actions over direct API calls to a signed-in account. | Verified page state after each step |
| 3 | Wait for the specific element or text that proves the previous action landed. | Block reports |
| 4 | Type at a human pace; do not paste long values into every field. | Block reports |
| 5 | Keep to one tab and one flow; do not open parallel sessions on the same account. | Block reports |
| 6 | Check the page after every submit; success messages lie less than tool exit codes but still need reading. | Block reports |
| 7 | On a captcha, rate limit or security challenge: stop and report, never push through. | Block reports |
| 8 | Record what was done, in order, so it can be audited. | Block reports |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
