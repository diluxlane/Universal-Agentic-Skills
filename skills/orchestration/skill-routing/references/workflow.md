# Workflow — skill-routing

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Normalize the request into goal, deliverable and constraints. | A shortlist with reasons |
| 2 | Shortlist by trigger match, not by keyword similarity alone. | A rejected list with reasons |
| 3 | Remove skills whose exclusions match the request. | A capability gap statement when nothing matches |
| 4 | Expand one level of required dependencies and stop; do not chase the graph. | A capability gap statement when nothing matches |
| 5 | Check each shortlisted skill's tools and permission class against what is actually available. | A capability gap statement when nothing matches |
| 6 | Cap the shortlist at five skills and rank by expected effect on the deliverable. | A capability gap statement when nothing matches |
| 7 | Record the selection with a one-line reason per skill, and the skills considered and rejected. | A capability gap statement when nothing matches |
| 8 | If nothing matches, say so and fall back to a generic workflow rather than inventing capability. | A capability gap statement when nothing matches |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
