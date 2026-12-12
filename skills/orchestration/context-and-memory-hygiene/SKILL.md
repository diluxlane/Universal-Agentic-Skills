---
name: context-and-memory-hygiene
description: Keep working state scoped, minimal and protected: what to carry, what to summarise, what to discard and what must never leave the task. Use for long runs, hand-offs and anything holding personal data.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "orchestration"
  permission_class: "R0"
---

# Context And Memory Hygiene

Preserve the facts that matter, drop the rest, and keep private material inside the boundary it belongs to.

## When to use

- A run is long or will be handed to another agent
- The work touches personal or client data
- Context is being filled by large tool outputs

## When not to use

- A short single-turn task with no personal data

## Inputs

- The task boundary and its owner
- Which facts are load-bearing
- What may be disclosed and to whom

## Prerequisites and tools

- Tools: `any`
- Permission class: R0
- Requires: none

## Procedure

1. Name the load-bearing facts: identifiers, decisions, constraints, permissions.
2. Name what is disposable: raw dumps, repeated text, superseded drafts.
3. Summarise bulky results to the fields the next step needs, keeping the original available by reference.
4. Separate private evidence from deliverable content; keep private evidence out of anything shared.
5. At a hand-off, pass the request, decisions made, and supporting results; never pass secrets.
6. Before delivery, scan the output for anything that belongs only to the private side.
7. Record what was discarded so a later question can be traced back to its source.

## Outputs

- A working-state summary
- A private/public split
- A discard log

## Acceptance checks

- Load-bearing facts are written down, not remembered
- No secret or credential crosses a boundary
- Discarded material is traceable to its source
- The hand-off stands alone

## Limitations

- Summaries are not evidence; keep a pointer to the original
- Do not retain personal data beyond the task's need

## Sources

- Anthropic, Building effective agents — https://www.anthropic.com/research/building-effective-agents — context management in agent loops

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
