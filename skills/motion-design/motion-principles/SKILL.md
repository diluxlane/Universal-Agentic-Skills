---
name: motion-principles
description: Choose motion by intent rather than taste: easing curves named by what they communicate, duration by element weight, stagger spacing with a cap, the anticipation and follow-through pair, beat-sync maths, spring versus duration, a diagnosis table for motion that reads stiff, floaty, cheap or mechanical, and a direction layer of tone matrix, named personalities and a written motion-language spec. Use when motion feels wrong and you need the cause, or when choosing curves and timings for a reel or a site.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "motion-design"
  permission_class: "R0-R1"
---

# Motion principles

Motion is a language with grammar. This skill gives the vocabulary to say what a movement is for, and the numbers that make it read as intended.

## When to use

- Motion feels stiff, floaty, cheap or mechanical and you need the cause.
- You are choosing curves and durations for a new site or reel.
- A brand needs a written motion language rather than ad-hoc effects.

## When not to use

- Interface feedback timing, which belongs to fluid interface motion.
- A full film, which needs direction before principles.

## Inputs

- The element and its role (primary, supporting, ambient).
- The tone: calm, playful, premium, technical.
- The delivery medium and its frame budget.

## Prerequisites and tools

- Tools: any animation runtime; a frame-by-frame reviewer.
- Permission class: R0-R1.
- Requires: none.

## Procedure

1. Decide what the movement says before how it looks: arriving, leaving, confirming, drawing attention, or showing weight.
2. Choose the curve by intent: ease-out for something entering the user's attention, ease-in for leaving, ease-in-out for a move between two resting states, a spring when the user's gesture drives it.
3. Size the duration by weight: small elements 120-200 ms, medium 200-350 ms, large or full-screen 350-600 ms. Distance matters less than perceived mass.
4. Stagger deliberately: 40-80 ms between items, capped so the last item starts before the first finishes; never a stagger longer than the group's own duration.
5. Add anticipation and follow-through together: a small counter-move before a big one, and an overshoot or settle after it. One without the other reads as a twitch or a slide.
6. Sync to the beat when there is music: place hits on beats, and derive the interval from the tempo rather than guessing.
7. Prefer a spring when the motion can be interrupted, a duration-based curve when it cannot.
8. Write the language down: a short spec naming the curves, durations, stagger and tone for the project, so the next piece matches.

## Outputs

- A curve and duration decision per element, with the reason.
- A motion-language spec for the project.
- A diagnosis of any motion that reads wrong, naming the cause.

## Acceptance checks

- Every duration is justified by element weight, not habit.
- Stagger never delays the last item past the group's own end.
- Anticipation and follow-through appear together or not at all.
- The spec exists and the piece follows it.

## Limitations

- Numbers are starting points; they need tuning on the target device.
- Tone words are subjective; the spec only helps if the team agrees on them.
- Principles cannot rescue a composition with no idea.

## Sources

- iart-ai/motion-skills — https://github.com/iart-ai/motion-skills — MIT; easing, duration, stagger, anticipation, beat-sync and diagnosis guidance read 2026-12-22.
- Material Design motion guidance — https://m3.material.io/styles/motion/overview — duration and easing families.
- LottieFiles motion-design-skill — https://github.com/LottieFiles/motion-design-skill — MIT; motion personalities, the twelve principles adapted for UI, emotion mapping and choreography, folded into `references/personality-and-disney.md` (read 2026-12-24).

See `references/diagnosis.md` for the diagnosis table, `references/personality-and-disney.md` for motion personality, the twelve principles adapted for UI and the choreography roles, and `LIMITS.md` for scope and change history.
