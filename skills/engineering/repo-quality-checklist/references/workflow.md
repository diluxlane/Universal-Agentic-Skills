# Workflow — repo-quality-checklist

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Check the one-line description: does it say what it is and who it is for? | Gap list ordered by leverage |
| 2 | Read the README as a stranger: can you run it in under five minutes? | Fixes applied |
| 3 | Confirm a licence file exists and matches the intent. | Remaining gaps |
| 4 | Look for a way to run the tests and see they pass. | Remaining gaps |
| 5 | Look for CONTRIBUTING, issue templates and a security contact. | Remaining gaps |
| 6 | Check maintenance signals honestly: last commit, open issues, release tags. | Remaining gaps |
| 7 | Fix the highest-leverage gap first; do not rewrite everything. | Remaining gaps |
| 8 | Record what is still missing rather than overstating maturity. | Remaining gaps |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
