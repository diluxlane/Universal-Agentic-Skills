# Workflow — responsive-qa

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Fix the breakpoint set: 320, 375, 768, 1024, 1440 and one very wide. | Breakpoint matrix with pass or fail |
| 2 | Test with the longest realistic string in every text slot. | Screenshots of failures |
| 3 | Test the empty state: no items, no image, failed request. | Fix list |
| 4 | Test keyboard only: tab order, focus visibility, escape from modals. | Fix list |
| 5 | Test at 200 percent zoom and with reduced motion enabled. | Fix list |
| 6 | Check horizontal scroll at each breakpoint; find the element that causes it. | Fix list |
| 7 | Check images for layout shift and missing alt text. | Fix list |
| 8 | Record each failure with breakpoint, element and a screenshot. | Fix list |
| 9 | Re-test after fixes at the same breakpoints. | Fix list |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
