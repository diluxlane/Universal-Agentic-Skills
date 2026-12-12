# Workflow — ux-heuristics-audit

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Walk the flow as the user, in order, noting where you hesitate. | Issue list with heuristic, consequence and fix |
| 2 | Check each heuristic in turn: system status, match to the real world, user control, consistency, error prevention, recognition over recall, efficiency, minimal design, error recovery, help. | Ranked priorities |
| 3 | Apply the laws that decide most calls: Fitts, Hick, Miller, Jakob, proximity, common region. | Taste items marked separately |
| 4 | For each issue, write the user consequence in one sentence. | Taste items marked separately |
| 5 | Rank by consequence and frequency, not by how easy the fix is. | Taste items marked separately |
| 6 | Separate defects from taste; label taste as taste. | Taste items marked separately |
| 7 | Propose the smallest fix per issue. | Taste items marked separately |
| 8 | Re-check the top three after the fix. | Taste items marked separately |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
