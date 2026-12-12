---
name: storyboard-first-motion
description: Lock a storyboard and a technical contract before building any motion or video: beats, durations, what moves, what the viewer must understand at each beat.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "motion-design"
  permission_class: "R1-R2"
---

# Storyboard First Motion

Stop expensive re-renders caused by building before the story is settled.

## When to use

- A short motion piece, ad or reel is being produced
- A previous attempt was rejected for structure, not craft

## When not to use

- A single transition on a page

## Inputs

- The brief or reference
- Duration and format
- The one thing the viewer must take away

## Prerequisites and tools

- Tools: `any`
- Permission class: R1-R2
- Requires: none

## Procedure

1. Write the single takeaway in one sentence.
2. Break the duration into beats with a purpose for each.
3. For each beat: what is on screen, what moves, what the viewer learns.
4. Get the storyboard approved before any build.
5. Write the technical contract: canvas, frame rate, fonts, assets, render target.
6. Build beat by beat, rendering each beat before moving on.
7. Review at real speed, not frame by frame only.
8. Keep every iteration's output so a rejected round can be compared.

## Outputs

- Approved storyboard
- Technical contract
- Per-beat renders

## Acceptance checks

- Takeaway is one sentence
- Beats have purposes, not just durations
- Approval came before building
- Reviewed at real speed

## Limitations

- Approval gates cost time up front and save more later
- A storyboard cannot prove the render will look right

## Sources

- Anthropic, Building effective agents — https://www.anthropic.com/research/building-effective-agents — human checkpoints in agent workflows
- MDN, requestAnimationFrame — https://developer.mozilla.org/en-US/docs/Web/API/window/requestAnimationFrame — frame pacing in browser renders

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
