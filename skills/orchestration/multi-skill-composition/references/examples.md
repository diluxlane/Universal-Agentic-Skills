# Examples — multi-skill-composition

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A promo video needs a brief, a storyboard, a render and a rights check. The pipeline passes brief.md to storyboard, storyboard.md to render, and assets.csv to the rights check; the rights check is run by a stage that did not source the assets.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: Pipeline with artefacts and owners, Conflict register with resolutions, One consolidated delivery report.

**Result.** One report at the end instead of four, and a rights gate that is genuinely independent.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
