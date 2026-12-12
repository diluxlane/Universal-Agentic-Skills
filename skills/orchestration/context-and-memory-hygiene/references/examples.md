# Examples — context-and-memory-hygiene

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A long build run collects 40 pages of tool output. The agent keeps the decisions, the file paths and the failing test names, drops the raw HTML, and hands off with a five-line state summary.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: A working-state summary, A private/public split, A discard log.

**Result.** The next agent can continue without re-reading 40 pages, and no client data travels with it.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
