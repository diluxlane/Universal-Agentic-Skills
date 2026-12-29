---
name: video-component-library
description: Build a video from reusable live HTML/GSAP components instead of footage - choose a theme, a caption style and one animation per beat, copy each piece with the assets it needs, then render it - with the design rules that make the result look intentional rather than assembled.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R1"
---

# Video component library

A video assembled from components that already exist: captions, motion pieces, themes, backgrounds, cut-outs, sound effects and music, each a single file with one paused timeline and an editable configuration block.

## When to use

- A vertical short, explainer, launch film or caption-driven video where no footage exists.
- When the video needs kinetic type, a consistent look across scenes, or a series of videos in one style.
- When a person who does not code will need to change the words or the colours afterwards.
- When sound design matters but a composer is not available.

## When not to use

- Footage-driven editing, colour grading or audio mastering.
- A one-off graphic that a single static export would serve.
- When the brand system is fixed and no theme in reach matches it; the components will fight the brand.

## Inputs

- The script, split into beats, with what each beat must show.
- Whether a person is on camera, which decides the caption and animation variants.
- The look: a theme, or the brand palette and typefaces.
- The target: aspect ratio, duration, frame rate.
- Music and sound needs: mood, and whether any move should be silent.

## Prerequisites and tools

- A component library in reach, local or fetched on demand; the catalogue in `tools/catalog.md` lists candidates.
- A renderer (see `html-to-video` for the contract).
- Permission class R0-R1: local assembly and rendering.

## Procedure

1. **List the beats before choosing anything.** For each line: what it needs (hook, caption, number, comparison, transition, ending) and whether a speaker is on screen.
2. **Pick the theme first,** then read its own notes: palette, typography, timing and don'ts. The theme's rules win over any general rule below.
3. **Pick the caption style** that fits the theme and the speaker/faceless decision.
4. **Pick one animation per beat by the job it does,** not by which looks best in isolation. Two "hero" moves in a row flatten both.
5. **Pick backgrounds, cut-outs, sound and music last,** after the visual skeleton exists.
6. **Copy each piece into the project with its assets,** then edit only its configuration block: the words, the numbers, the accent colour, the timing.
7. **Replace every stand-in asset** with real footage or your own cut-outs before rendering.
8. **Render and watch it once at speed, once frame by frame.** Pacing problems only appear at speed; overlap problems only appear frame by frame.

## Outputs

- A project whose scenes are copies of library pieces with edited configuration.
- A list of which piece was used for which beat, and why.
- The rendered file, verified (see `html-to-video`).

## Acceptance checks

- Every beat has exactly one primary move.
- The theme's palette and type are used, not mixed with a second look.
- Caption and animation variants match the speaker/faceless decision.
- No stand-in presenter or placeholder asset survives to the render.
- Something moves on the first frame; the first two seconds carry the most interesting picture.
- The final file was watched, not just rendered.

## Limitations

- A library gives you a look; it does not write the script or decide the argument.
- Components age: a copied piece keeps the library's assumptions about timing and safe zones.
- Music and effects from a library still need licence checking for commercial use.
- Sync of a library copy is a decision, not automatic: updating can overwrite local edits.

## Sources

- Aaryan6, AI Video Library — https://github.com/Aaryan6/ai-video-library — the component sections, the zero-clone copy pattern and the design rules, restated; MIT
- GSAP documentation — https://gsap.com/docs/v3/ — the paused-timeline model every component uses
- Platform safe-zone guidance for vertical video (bottom controls and right-side action rail) — general published guidance, restated as a rule of thumb

See `references/` for the plan order, the design rules and a worked example. See `LIMITS.md` for scope and change history.
