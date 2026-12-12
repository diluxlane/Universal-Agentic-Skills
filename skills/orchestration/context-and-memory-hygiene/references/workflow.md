# Workflow — context-and-memory-hygiene

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Name the load-bearing facts: identifiers, decisions, constraints, permissions. | A working-state summary |
| 2 | Name what is disposable: raw dumps, repeated text, superseded drafts. | A private/public split |
| 3 | Summarise bulky results to the fields the next step needs, keeping the original available by reference. | A discard log |
| 4 | Separate private evidence from deliverable content; keep private evidence out of anything shared. | A discard log |
| 5 | At a hand-off, pass the request, decisions made, and supporting results; never pass secrets. | A discard log |
| 6 | Before delivery, scan the output for anything that belongs only to the private side. | A discard log |
| 7 | Record what was discarded so a later question can be traced back to its source. | A discard log |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
