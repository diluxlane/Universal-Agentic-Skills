---
name: skill-routing
description: Select the smallest sufficient set of skills for a request using metadata, triggers and prerequisites, and record why each was chosen. Use when a task spans several domains or when the right method is not obvious.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "orchestration"
  permission_class: "R0"
---

# Skill Routing

Match a request to the skills that actually change the outcome, instead of running everything or nothing.

## When to use

- The task type is unfamiliar or crosses domains
- Several skills could apply and choosing badly wastes the run
- A skill was requested by name and needs an applicability check

## When not to use

- A single skill obviously covers the whole request
- The request is a direct factual answer

## Inputs

- Registry entries: id, summary, triggers, exclusions, requires, tools, permission_class
- The normalized request

## Prerequisites and tools

- Tools: `any`
- Permission class: R0
- Requires: none

## Procedure

1. Normalize the request into goal, deliverable and constraints.
2. Shortlist by trigger match, not by keyword similarity alone.
3. Remove skills whose exclusions match the request.
4. Expand one level of required dependencies and stop; do not chase the graph.
5. Check each shortlisted skill's tools and permission class against what is actually available.
6. Cap the shortlist at five skills and rank by expected effect on the deliverable.
7. Record the selection with a one-line reason per skill, and the skills considered and rejected.
8. If nothing matches, say so and fall back to a generic workflow rather than inventing capability.

## Outputs

- A shortlist with reasons
- A rejected list with reasons
- A capability gap statement when nothing matches

## Acceptance checks

- Every selected skill has a stated reason
- No skill was selected only because it exists
- Unavailable tools were detected before starting
- Rejections are recorded, not silently dropped

## Limitations

- Routing does not grant permission; each selected skill re-checks permissions
- A requested skill that fails applicability must be reported, not run anyway

## Sources

- Agent Skills specification — https://agentskills.io/specification — package metadata and progressive disclosure

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
