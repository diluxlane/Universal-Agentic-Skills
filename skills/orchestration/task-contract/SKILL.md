---
name: task-contract
description: Write a short written contract before any substantial job: what will be done, what will not, and what done means. Use before multi-step work, before touching an external account, or when scope is vague.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "orchestration"
  permission_class: "R0-R2"
---

# Task Contract

Turn a request into an explicit, checkable contract so the work cannot drift and the person can see what they are getting before it exists.

## When to use

- A task needs more than two steps, or more than one tool
- The request is vague about scope, output or audience
- Work will touch an external account, file, or repository
- A deadline or cost makes rework expensive

## When not to use

- A single factual answer or a one-line lookup
- The person already supplied an explicit contract

## Inputs

- The request, verbatim
- Known constraints: time, budget, permissions, audience
- What the person will do with the result

## Prerequisites and tools

- Tools: `any`
- Permission class: R0-R2
- Requires: none

## Procedure

1. Restate the goal in one sentence in your own words.
2. List the deliverables with their exact form (message, file, page, commit).
3. List what is explicitly out of scope, including near-misses a reasonable person might expect.
4. State the definition of done as observable checks, not adjectives.
5. Name the permissions and accounts the work will touch, and the ones it will not.
6. Record reversible defaults you are choosing where the request is silent.
7. Put the one open question that materially changes the work at the end, and continue everything the answer does not block.
8. Re-read the contract before delivery and mark each line met, partial or missed.

## Outputs

- A contract of at most 12 lines
- A done-check list that maps to evidence

## Acceptance checks

- Every deliverable has a form and a destination
- Out-of-scope names the tempting near-miss
- Done is observable by someone else
- Open questions are separated from decisions already taken

## Limitations

- A contract is not approval for spending, publishing or messaging
- Do not turn a contract into a plan the person must read before work starts; keep it short

## Sources

- Anthropic, Building effective agents — https://www.anthropic.com/research/building-effective-agents — workflow patterns and when an agent is worth the complexity

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
