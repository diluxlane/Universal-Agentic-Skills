---
name: multi-skill-composition
description: Compose several skills into one ordered workflow, resolving conflicts between their instructions and defining the hand-off artefacts. Use when a deliverable needs design, engineering and quality work at once.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "orchestration"
  permission_class: "R0-R2"
---

# Multi Skill Composition

Make a multi-skill run behave like one coherent process with explicit hand-offs instead of several skills talking past each other.

## When to use

- Three or more skills apply
- Two skills give conflicting instructions
- The output of one skill is the input of another

## When not to use

- One skill covers the work

## Inputs

- The selected skills and their contracts
- The deliverable definition of done

## Prerequisites and tools

- Tools: `any`
- Permission class: R0-R2
- Requires: skill-routing

## Procedure

1. Write the ordered pipeline with one line per stage and its output artefact.
2. Name the hand-off artefact for each boundary (brief, spec, diff, test report, review note).
3. Detect conflicts explicitly: where two skills disagree, resolve by host rules, then user authorisation, then task constraints, then skill text.
4. Assign each verification to a stage that did not produce the artefact.
5. Set a budget per stage: time, calls, retries.
6. Define the abort condition and what partial result is reported if a stage fails.
7. Run stages in order; parallelize only stages with no shared input.
8. Close with a single consolidated report, not one report per skill.

## Outputs

- Pipeline with artefacts and owners
- Conflict register with resolutions
- One consolidated delivery report

## Acceptance checks

- Every boundary has a named artefact
- No stage verifies its own output
- Conflicts are recorded with the rule that resolved them
- A failed stage leaves a usable partial

## Limitations

- Composition must not multiply permissions; the strictest applicable permission wins
- Do not parallelize stages that write to the same resource

## Sources

- Anthropic, Building effective agents — https://www.anthropic.com/research/building-effective-agents — orchestrator and evaluator patterns

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
