---
name: motion-spec-and-measure
description: Reproduce a motion reference by measuring it first: frame timings, displacement, easing and hold durations, written as a spec, then built and compared frame by frame.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "motion-design"
  permission_class: "R1-R2"
---

# Motion Spec And Measure

Replace guessing at motion with a measured spec that can be checked.

## When to use

- A motion reference must be matched
- A rendered animation looks wrong but the cause is unclear

## When not to use

- Original motion with no reference

## Inputs

- The reference clip
- The target frame rate and canvas

## Prerequisites and tools

- Tools: `python3`
- Permission class: R1-R2
- Requires: storyboard-first-motion

## Procedure

1. Extract frames at a fixed interval and count them.
2. Measure per element: start frame, end frame, displacement, overshoot, hold.
3. Derive easing from the position curve at three points.
4. Write the spec as a table: element, property, from, to, start, duration, easing.
5. Build to the spec, not to the feel.
6. Render at the same frame rate and compare side by side, frame by frame.
7. Score the difference and fix the largest deviation first.
8. Repeat until the deviation is below the stated tolerance.

## Outputs

- Measurement table
- Easing derivation
- Comparison evidence per iteration

## Acceptance checks

- Timings counted, not estimated
- Easing derived from data
- Comparison done at matched frame rates
- Tolerance stated

## Limitations

- Measurement accuracy is bounded by the source frame rate
- Matching a reference does not mean the reference was lawful to copy

## Sources

- MDN, CSS easing functions — https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function — the curve definitions used in the spec
- GSAP documentation — https://gsap.com/docs/v3/ — timeline control when a CSS-only approach is insufficient

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
