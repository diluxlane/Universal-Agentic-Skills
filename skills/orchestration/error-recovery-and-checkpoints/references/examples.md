# Examples — error-recovery-and-checkpoints

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A file upload times out. The agent reads the destination folder before retrying, finds the file already there, and does not upload a duplicate. The checkpoint records the file as uploaded with its hash.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: Failure classification, Verified post-failure state, Checkpoint record, Root cause note.

**Result.** No duplicate, no blind retry, and a state someone else can resume from.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
