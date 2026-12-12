# Workflow — accessibility-contrast-check

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Validate both inputs as hex; reject anything else with a clear message. | Ratio to two decimals |
| 2 | Convert to relative luminance using the WCAG formula with sRGB linearisation. | Pass or fail per level |
| 3 | Compute the ratio with unrounded values; round only for display. | Input echo for reproducibility |
| 4 | Compare against 4.5:1 for normal text, 3:1 for large text and UI components. | Input echo for reproducibility |
| 5 | Compare against 7:1 and 4.5:1 for AAA normal and large text. | Input echo for reproducibility |
| 6 | Report both orders of the pair, since ratio is symmetric but the roles are not. | Input echo for reproducibility |
| 7 | State that contrast alone is not WCAG conformance. | Input echo for reproducibility |
| 8 | Run the bundled tests after any change to the script. | Input echo for reproducibility |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
