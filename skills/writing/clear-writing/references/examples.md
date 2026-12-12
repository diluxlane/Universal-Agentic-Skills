# Examples — clear-writing

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A status update opens with 'I just wanted to reach out regarding'. It becomes 'The deploy is blocked on one failing test' with the detail after it.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: Final text, Change note where meaning shifted.

**Result.** The reader knows the state in the first line.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
