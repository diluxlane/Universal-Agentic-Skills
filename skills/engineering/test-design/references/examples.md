# Examples — test-design

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A colour-contrast script is tested with equal colours (ratio 1), the boundary pair that lands exactly on 4.5, a three-digit hex, and an invalid string. The boundary uses unrounded values.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: Test cases mapped to properties, Run log with versions, Skipped cases with reasons.

**Result.** The suite proves the threshold logic, not just that the script runs.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
