---
name: grilling-interview
description: Interview a person relentlessly until the plan is genuinely shared - a design tree, a frontier of questions whose prerequisites are settled, numbered rounds with a recommended answer on every question, and facts looked up by the agent instead of asked - then stop and build nothing until they confirm.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "reasoning"
  permission_class: "R0-R1"
---

# The grilling interview

Turn a fuzzy plan into a settled one by asking the right questions in the right order, and by not asking anything you could look up.

## When to use

- Before anything expensive or hard to undo: a fixed-price build, a paid API route, a pricing decision, a launch plan, an architecture.
- When a brief has been answered twice with different answers.
- When someone says "you decide" about something they will have an opinion on later.
- When requirements keep changing after work has started.

## When not to use

- A task that is already fully specified; the interview becomes an interrogation.
- A question with one factual answer the environment holds: look it up.
- Emergency work where the cost of asking exceeds the cost of a reversible default; then state the default and proceed.
- Ordinary discovery or a status catch-up.

## Inputs

- The goal in the person's own words, however vague.
- The decisions already made, and by whom.
- What the environment can answer: files, the live system, prices, current sources, account state.
- The cost of being wrong: what is hard to undo.

## Prerequisites and tools

- A conversation channel that can wait between rounds.
- Read access to whatever holds the facts: repository, account, product page, logs.
- Permission class R0-R1: asking, reading and planning. The interview authorises nothing.

## Procedure

1. **Build the design tree.** Every decision branches into the decisions that hang off it. Write the tree down, at least as a nested list, so nothing is silently assumed.
2. **Compute the frontier.** The frontier is every decision whose prerequisites are already settled - what can be asked now without guessing at an answer not yet heard.
3. **Look up the facts yourself.** Anything the environment can answer, you answer. Asking a person for a file, a price or a current setting you could read is a failure of the interview, not thoroughness.
4. **Ask the whole frontier in one round.** Number every question. Give your recommended answer on each, phrased so "yes" accepts it. Never mix a question whose answer depends on another open question into the same round.
5. **Stop and wait.** Do not answer your own questions, and do not start work in the gaps.
6. **Recompute and repeat.** Settled decisions push the frontier outward and unblock what was waiting. Ask the next round.
7. **Close when the frontier is empty.** Every branch visited, every fact looked up, nothing assumed. Restate the shared understanding in a few lines and ask for confirmation before starting.
8. **If a round goes unanswered, the work waits.** Report the wait rather than filling it with assumptions.

## Outputs

- The design tree, as a file or a list.
- The rounds, with each question numbered and each recommendation recorded.
- A closing restatement of the plan: what will be built, what will not, and what was assumed and why.
- An explicit confirmation before any work starts.

## Acceptance checks

- Every question in a round had its prerequisites settled.
- Every question carried a recommendation.
- No fact was asked of the person that the environment could answer.
- The tree shows which branches are settled and which are open.
- The closing restatement matches the answers actually given.
- No work began before confirmation.

## Limitations

- A person can answer confidently and still be wrong; the interview settles intent, not truth.
- It cannot resolve a decision nobody has authority to make; it can only surface that.
- It costs the person's attention, so it must not be run on a task that is already clear.
- Rounds assume the person will answer; a silent counterparty stops the process by design.

## Sources

- Matt Pocock, `grilling` and `grill-me` skills in the skills repository — https://github.com/mattpocock/skills — the design tree, the frontier, numbered rounds with recommendations, and the stopping rule; restated
- The plain-English interview technique in professional requirements practice: one topic per question, no compound questions
- Design rationale for looking facts up rather than asking: documented agent-interaction guidance from Anthropic — https://www.anthropic.com/

See `references/` for the round format, a worked interview and the checklist. See `LIMITS.md` for scope and change history.
