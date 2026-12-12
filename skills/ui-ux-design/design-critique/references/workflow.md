# Workflow — design-critique

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | State the purpose in one line; if you cannot, stop and fix that first. | Ordered critique |
| 2 | Hierarchy: is there exactly one primary action and one entry point for the eye? | Top three changes |
| 3 | System: are type scale, spacing and colour drawn from a small set, or ad hoc? | Genericity flags |
| 4 | Craft: alignment, optical spacing, line length, image crop, contrast. | Genericity flags |
| 5 | Genericity check: centred hero with three feature cards, gradient blob, stock illustration, emoji icons, default system font at default weight, purple-blue gradient, uniform border radius everywhere. | Genericity flags |
| 6 | Content check: does the copy say something specific, or is it placeholder-shaped? | Genericity flags |
| 7 | Name the three changes with the highest quality return. | Genericity flags |
| 8 | Re-look after the change, at real size, on a real screen. | Genericity flags |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
