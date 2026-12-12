# Examples — motion-spec-and-measure

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A reference logo reveal is measured at 24 frames for the mark and 36 for the wordmark, with a 4-frame overshoot. The spec is written as a table and the render is compared frame by frame.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: Measurement table, Easing derivation, Comparison evidence per iteration.

**Result.** A match that can be checked rather than argued about.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
