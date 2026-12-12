# Workflow — accessibility-audit

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Navigate with the keyboard only: reach every control, see focus, escape every overlay. | Findings mapped to WCAG criteria |
| 2 | Check accessible names: buttons, links, inputs, images with meaning. | Keyboard walk notes |
| 3 | Check landmarks and heading order; does the page make sense as an outline? | Untested areas |
| 4 | Check forms: labels, required state, error message association, recovery. | Untested areas |
| 5 | Check target size against 24x24 CSS pixels minimum. | Untested areas |
| 6 | Check motion and timing: pause, stop, reduced motion. | Untested areas |
| 7 | Check that nothing depends on colour alone. | Untested areas |
| 8 | Record each failure against the specific WCAG criterion. | Untested areas |
| 9 | State clearly what was not tested, such as screen-reader output on every platform. | Untested areas |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
