# Workflow — storyboard-first-motion

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Write the single takeaway in one sentence. | Approved storyboard |
| 2 | Break the duration into beats with a purpose for each. | Technical contract |
| 3 | For each beat: what is on screen, what moves, what the viewer learns. | Per-beat renders |
| 4 | Get the storyboard approved before any build. | Per-beat renders |
| 5 | Write the technical contract: canvas, frame rate, fonts, assets, render target. | Per-beat renders |
| 6 | Build beat by beat, rendering each beat before moving on. | Per-beat renders |
| 7 | Review at real speed, not frame by frame only. | Per-beat renders |
| 8 | Keep every iteration's output so a rejected round can be compared. | Per-beat renders |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
