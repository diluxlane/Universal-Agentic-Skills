---
name: directed-short-film
description: Turn one idea into a short film with sound by deciding movement, light, camera and sound on a one-page direction sheet before any code, building the film as a single file whose every frame is a pure function of time, running checks for steady-speed moves, missing wind-up, silent hits and dead air, judging a contact sheet plus full-size stills, and rendering a vertical mp4 with synthesised sound. Use for a launch film, a brand piece or any short animation where direction should be settled before the build and sound must land on exact frames.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "motion-design"
  permission_class: "R0-R1"
---

# Directed short film

Cheap animation is what happens when nobody decided anything: everything moves at one speed, everything is lit the same, nothing makes a noise. So decide all four tracks before writing a line of scene code.

## When to use

- One idea has to become a short film with sound, not a slideshow with music.
- A launch, brand or product piece needs direction rather than effects.
- You want the render reproducible: same input, same frames.

## When not to use

- Reproducing an existing reel frame by frame; that is a rebuild, not a direction.
- A product ad with a fixed storyboard; that is a different pipeline.
- Live action, or anything needing footage you do not have.

## Inputs

- One sentence: the idea.
- The format and duration, the brand's tone, and where it will play.
- The assets that must appear, if any.

## Prerequisites and tools

- Tools: a headless browser for frames, ffmpeg for the encode, a synthesiser for sound.
- Permission class: R0-R1.
- Requires: none.

## Procedure

1. Write a one-page direction sheet before any code: the movement (what moves and how), the light (rig and direction), the camera (one move, eased), and the sound (what is heard and on which beat). No code until the sheet reads like a decision.
2. Build one film file where every frame is a pure function of time: given t, the scene returns exactly one state. No accumulated state, no randomness without a seed, so any frame can be rendered alone.
3. Use a small toolkit, not a library of effects: a few eased moves, a handful of light rigs, one camera move, and procedural sound placed on named events.
4. Place sound on the animation's own events, not on a guessed grid: the hit is when the thing lands, the wind-up is when it starts moving.
5. Run the checks before looking at frames: constant-speed moves that should ease, hits with no wind-up, hits with no sound, dead air longer than the intent, focus that is not the brightest area, a hero that is tiny or blank.
6. Judge stills, not the timeline: a 16-frame contact sheet for rhythm, then full-size stills for the frames that carry the story.
7. Render at the delivery size and rate, with sound muxed in, and check the file: duration, frame rate, audio present, no black frames at the head.
8. Keep the player file: an HTML page that plays the film with its tracks draggable, so the next person can see how it was built.

## Outputs

- The direction sheet.
- The film source with deterministic frames.
- A rendered mp4 with sound, plus the contact sheet and the player page.

## Acceptance checks

- Every frame can be rendered from its timestamp alone.
- Every hit has a wind-up and a sound; no dead air beyond intent.
- The contact sheet shows variety, not one repeated composition.
- The rendered file matches the stated size, rate and duration, with audio.

## Limitations

- Synthesised sound is not a score; it carries hits and beds, not melody.
- Deterministic frames cost render time on long pieces.
- Direction is judgement; the sheet can be wrong in a way no check catches.

## Sources

- Director skill package supplied as a zip of source files (SKILL.md, reference/film.md, two example scenes, a small motion/sound/stage library and a render script), read 2026-12-20. No licence stated by its author: the method is described in original words and none of its files are redistributed.
- MDN, Web Animations and canvas timing — https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame — the frame clock a pure-function film is built on.

See `references/` for the direction sheet and the checks, and `LIMITS.md` for scope and change history.
