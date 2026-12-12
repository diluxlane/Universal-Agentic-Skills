# Examples — skill-routing

All examples are synthetic. No real client, account or personal data is used.

## Example 1 — typical case

**Situation.** A request asks for a launch page with motion, copy and a deploy. Trigger matching selects reference-informed-design, visual-hierarchy-and-type, animation-toolkit, responsive-qa and release-readiness, and rejects seo-audit because the page is not public yet.

**What the skill does.** It follows the numbered procedure in `SKILL.md`, producing: A shortlist with reasons, A rejected list with reasons, A capability gap statement when nothing matches.

**Result.** Five skills with reasons, one rejection with a reason, no unfounded capability claim.

## Example 2 — boundary case

**Situation.** The task arrives with one required input missing and no way to derive it.

**What the skill does.** It completes every step that does not depend on the missing input, states the gap explicitly, and asks one question rather than filling it with a plausible guess.

**Result.** A partial result that is honest about what is missing, instead of a complete-looking result that is wrong.

## Example 3 — refusal case

**Situation.** The request would require an action outside the skill's permission class or outside what the owner authorised.

**What the skill does.** It stops before the action, reports the exact permission gap, and continues any part of the work that is still permitted.
