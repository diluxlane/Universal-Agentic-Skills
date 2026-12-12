# Workflow — motion-spec-and-measure

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Extract frames at a fixed interval and count them. | Measurement table |
| 2 | Measure per element: start frame, end frame, displacement, overshoot, hold. | Easing derivation |
| 3 | Derive easing from the position curve at three points. | Comparison evidence per iteration |
| 4 | Write the spec as a table: element, property, from, to, start, duration, easing. | Comparison evidence per iteration |
| 5 | Build to the spec, not to the feel. | Comparison evidence per iteration |
| 6 | Render at the same frame rate and compare side by side, frame by frame. | Comparison evidence per iteration |
| 7 | Score the difference and fix the largest deviation first. | Comparison evidence per iteration |
| 8 | Repeat until the deviation is below the stated tolerance. | Comparison evidence per iteration |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
