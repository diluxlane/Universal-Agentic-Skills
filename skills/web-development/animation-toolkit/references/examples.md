# Examples — animation-toolkit

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A hero needs entrance motion. The spec sets a 260ms ease-out on transform and opacity, a 60ms stagger on three lines, and a reduced-motion path that shows everything immediately.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: Motion spec per element, Reduced-motion behaviour, Performance note.

**Result.** Motion with a stated purpose and a cost, plus an accessible default.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
