---
name: motion-principles
description: Timing, easing, stagger and the animation principles that survive contact with a real interface.
type: knowledge
metadata:
  version: "1.0.0"
  maturity: "L1"
---

# Motion Principles

## The principles that matter in UI

- **Ease-out** for entrances (fast start, settle), **ease-in** for exits, **ease-in-out** for movement between two on-screen states.
- **Anticipation and follow-through** in small doses: a slight overshoot reads as physical, a large one reads as broken.
- **Staging:** one thing moves at a time unless the movement is a group transition.
- **Timing:** 120-200ms for feedback, 200-400ms for transitions, longer only for storytelling. Distance and mass change the number.

## Stagger

40-80ms between related items. Above about 100ms the group stops reading as a group.

## Performance

Animate `transform` and `opacity`. Animating layout properties forces reflow and drops frames on mid-range phones.

## Accessibility

Honour `prefers-reduced-motion`: keep the state change, remove the travel. Never hide content behind a scroll trigger that a keyboard user cannot reach.

## When not to animate

When the motion explains nothing. Decorative motion costs attention and battery and buys nothing.

## Using this module

This is knowledge, not an executable procedure. It supports the domain skills that reference it. Where a procedure is needed, use the skill, not this page.

## Sources

Compiled from freely available public material and general professional practice; specific claims are attributed in the domain skills that cite this module. Verify any standard before relying on a threshold.
