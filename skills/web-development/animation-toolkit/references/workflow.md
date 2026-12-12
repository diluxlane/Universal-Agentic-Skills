# Workflow — animation-toolkit

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | State what the motion is for: orientation, feedback, emphasis or continuity. | Motion spec per element |
| 2 | Pick the cheapest technique that achieves it: CSS transition, CSS animation, scroll timeline, then JavaScript. | Reduced-motion behaviour |
| 3 | Set duration by distance and weight: 120-200ms for feedback, 200-400ms for transitions, longer only for storytelling. | Performance note |
| 4 | Set easing deliberately: ease-out for entrances, ease-in for exits, avoid linear except for continuous loops. | Performance note |
| 5 | Stagger related items by 40-80ms, not more. | Performance note |
| 6 | Animate transform and opacity; avoid animating layout properties. | Performance note |
| 7 | Provide a reduced-motion path that keeps the content usable. | Performance note |
| 8 | Measure: check for dropped frames on a mid-range device. | Performance note |
| 9 | Remove any motion that does not earn its cost. | Performance note |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
