---
name: animation-toolkit
description: Choose and tune web motion with a reason: what to animate, easing, duration, stagger and when motion should be off. Covers scroll-driven effects, transitions and reduced-motion behaviour.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "web-development"
  permission_class: "R1-R2"
---

# Animation Toolkit

Make motion feel intentional and fast rather than decorative and slow.

## When to use

- A page needs entrance, scroll or transition motion
- Existing motion feels janky or excessive

## When not to use

- Motion would not serve the content

## Inputs

- What the motion should communicate
- The performance budget
- The device range

## Prerequisites and tools

- Tools: `any`
- Permission class: R1-R2
- Requires: responsive-qa

## Procedure

1. State what the motion is for: orientation, feedback, emphasis or continuity.
2. Pick the cheapest technique that achieves it: CSS transition, CSS animation, scroll timeline, then JavaScript.
3. Set duration by distance and weight: 120-200ms for feedback, 200-400ms for transitions, longer only for storytelling.
4. Set easing deliberately: ease-out for entrances, ease-in for exits, avoid linear except for continuous loops.
5. Stagger related items by 40-80ms, not more.
6. Animate transform and opacity; avoid animating layout properties.
7. Provide a reduced-motion path that keeps the content usable.
8. Measure: check for dropped frames on a mid-range device.
9. Remove any motion that does not earn its cost.

## Outputs

- Motion spec per element
- Reduced-motion behaviour
- Performance note

## Acceptance checks

- Every animation has a stated purpose
- Only transform and opacity animate
- Reduced motion is handled
- Duration is justified, not defaulted

## Limitations

- Scroll effects can break accessibility if content is hidden until scrolled
- Motion cannot fix weak hierarchy

## Sources

- GSAP documentation — https://gsap.com/docs/v3/ — scroll and timeline APIs referenced by the source notes
- MDN, prefers-reduced-motion — https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion — the reduced-motion contract
- web.dev, Animations guide — https://web.dev/learn/css/animations — timing and performance basics

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
