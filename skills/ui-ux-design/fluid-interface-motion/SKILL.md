---
name: fluid-interface-motion
description: The layer under "should this animate at all": feedback on pointer-down, 1:1 direct manipulation, springs described as damping ratio and response, velocity handoff and momentum projection, anchored origins, materials that convey hierarchy, size-specific typography, reduced-motion and reduced-transparency equivalents, a choreography model of lead and support, and the tells that make a site feel like a website on a phone. Use when building or reviewing any interactive component, when motion feels stiff, floaty or cheap, or before shipping a UI that should feel physical rather than templated.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R0-R1"
---

# Fluid interface and motion

An interface feels alive when motion starts from the value already on screen, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant. Everything below serves that sentence.

## When to use

- Menus, sheets, drawers, carousels, mobile navigation, hover and press states.
- Motion "feels off" and you need the cause, not a different curve.
- A pre-delivery review of a UI that should feel premium.

## When not to use

- Static documents, posters or print.
- Decorative animation with no interaction behind it; that belongs to motion design, not interface motion.

## Inputs

- The component, running, at real size, on a real device.
- The input types it must support (mouse, touch, keyboard).
- The product's tone: calm and clinical, or warm and expressive.

## Prerequisites and tools

- Tools: a browser with device emulation and a performance panel.
- Permission class: R0-R1.
- Requires: none.

## Procedure

1. Kill latency first. Feedback on pointer-down, not on release. Audit debounces, artificial timers and transition waits on the input path; anything non-essential there is a regression.
2. Make manipulation direct. Content moves with the finger, respecting the grab offset; use pointer capture so tracking survives leaving the element; keep a short pointer history for velocity at release.
3. Never lock input during a transition. A closing sheet grabbed again follows the finger. Animate from the current on-screen value, not the target, or the interrupt jumps. Do not drive gesture motion with CSS transitions or keyframes: they cannot be grabbed or reversed.
4. Describe springs the way the platform does: damping ratio (overshoot; 1.0 is critically damped) and response (seconds to target). A safe house default is no bounce, response 0.4; add about 0.2 bounce only when the gesture carried momentum. Split 2D motion into independent X and Y springs.
5. Hand off velocity. Start the release spring at the finger's velocity, and project where the gesture was going before snapping to the nearest target (exponential decay, not the textbook parabola). That is what makes a flick feel thrown.
6. Keep space consistent: enter and exit along the same path; originate popovers and sheets from their trigger; rubber-band at boundaries; dim to focus, separate to keep flow.
7. Use material for hierarchy, not decoration: translucent surfaces with a blur let content scroll underneath; a light surface on another light surface destroys legibility; larger surfaces read as thicker, so stronger blur and deeper shadow.
8. Write three reduced-motion equivalents: `prefers-reduced-motion` swaps slides and springs for short cross-fades; `prefers-reduced-transparency` raises opacity and drops blur; `prefers-contrast` moves to near-solid backgrounds with a defined border.
9. Type by size: negative tracking on display sizes, slightly positive on small text; leading inversely to size; hierarchy from weight, size and leading as a set; space in rem so the user's text size still works.
10. Choreograph by cutting, not adding. Cast each moving element as lead (moves first, travels most), support (shorter, smaller follow) or ambient, and run the rest in parallel instead of a staggered trickle.

## Outputs

- A component whose motion survives interruption and reversal.
- A spring or curve decision per interaction, with numbers.
- Reduced-motion, reduced-transparency and contrast variants.

## Acceptance checks

- Pressing and releasing a control gives feedback before release.
- Grabbing a moving element mid-flight continues from where it is, with no jump.
- A flick lands on the target the user aimed at, not the nearest one to the finger.
- The component still communicates with motion disabled.
- No input is locked while an animation runs.

## Limitations

- These are heuristics from one design tradition; a deliberately mechanical or stepped style is a legitimate exception.
- Spring tuning needs testing on the target device; numbers from a desktop do not transfer to a low-end phone.
- Motion cannot rescue a layout whose hierarchy is wrong.

## Sources

- emilkowalski/skills — https://github.com/emilkowalski/skills — MIT; apple-design, improve-animations, review-animations, choreograph, animation-vocabulary, mobile-native, break-ui, learn-taste; read 2026-12-22.

See `references/` for the motion audit and the phone tells, and `LIMITS.md` for scope and change history.
