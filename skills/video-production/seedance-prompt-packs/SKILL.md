---
name: seedance-prompt-packs
description: Fifteen Seedance 2.0 style prompt packs plus an interview-driven UGC ad pipeline, from the UGC-Factory repo. Covers the input limits of Seedance on Higgsfield (up to 9 images, 3 videos, 3 audio, 12 assets total, 4 to 15 seconds at 720p, the @material reference syntax), the two-second hook framework with a dozen cinematic opener techniques and their prompt phrasing, the fifteen style packs (cinematic, 3d-cgi, cartoon, comic-to-video, fight-scenes, motion-design-ad, ecommerce-ad, anime-action, product-360, music-video, social-hook, brand-story, fashion-lookbook, food-beverage, real-estate), and the stateless casting flow that keeps one creator and one product consistent across an ad. Use when writing a Seedance prompt for a specific look, when an opener has to stop the scroll in two seconds, or when a UGC ad has to be cast and shot without a saved avatar.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R2"
---

# UGC Factory, the style packs

Source: `charlesdove977/UGC-Factory`, MIT, Copyright (c) 2026 Charles J Dove. Read on 2026-12-26: the main `skill/SKILL.md` in full, the fifteen style skills at description and section level (20,196 lines of skill text in total, most of it repeated reference blocks), and the repo README for the npm CLI. The CLI itself is recorded in the software section.

Two things here are worth keeping: the hard input limits of the model it targets, and the opener table.

## When to use

- Writing a Seedance 2.0 prompt for a specific look: cinematic, cartoon, anime, product 360, food, fashion lookbook, real estate, and the rest.
- An opener that has to earn the next two seconds.
- Casting a creator and a product for a one-off ad without keeping an avatar between runs.

## When not to use

- Long-form or multi-shot narrative video. This is a 4 to 15 second tool.
- Anything needing a persisted character across campaigns; the flow is deliberately stateless.

## What Seedance 2.0 on Higgsfield accepts

- Up to 9 images, 3 video clips, 3 audio files, and a maximum of 12 assets across all categories.
- Output 4 to 15 seconds at 720p with synchronized sound.
- `@material[name]` references an uploaded asset inside the prompt.
- Motion respects the reference material when it is provided, and renders consistently across sequential requests, which is what makes a shot list possible.

## The two-second hook framework

The claim: attention triggers within 0.5 to 2 seconds, platforms reward videos held past 2 seconds, and videos that win the first 2 seconds see several times the completion rate. The repo then gives twelve cinematic opener techniques with phrasing to paste:

- Extreme close-up snapping to a wide reveal: macro detail of a droplet or fabric weave, then a whip cut to an extreme wide at the half second.
- Black screen to a light burst: pure black, then an explosive burst from a named corner at 0.8s, lens flare blooming.
- Reverse motion: the action runs backwards for two seconds, water floating upward, smoke counterclockwise.
- Unexpected scale: a macro of a mundane object treated as a vast landscape, so the viewer cannot place the scale for two seconds.
- Silence then sound: 1.2 seconds of near silence, then a violent sound synchronized to a cut, freeze or blur.
- Extreme colour shift: cool desaturated open, then a hard correction to amber or neon at 0.6s.
- Fast movement entering from the edge, not the centre, with leading lines.
- A rack focus between two planes at 1s.
- Stark geometric contrast, asymmetrical framing.
- Eyes snapping open or locking to camera in low light.
- A disorienting camera roll of 45 to 180 degrees that stabilizes at the 2 second mark.
- Scale impossibility: a tiny figure in a vast landscape, or a huge object in a confined space.

Treat the numbers as the repo's recommended values, not measurements of ours.

## The fifteen style packs

Cinematic, 3D CGI, cartoon, comic-to-video, fight scenes, motion-design ad, ecommerce ad, anime action, product 360, music video, social hook, brand story, fashion lookbook, food and beverage, real estate. Each pack holds the look description, camera and light language, and prompt scaffolding for that style, so a request lands in the right register instead of a generic "cinematic" prompt.

## The casting flow

- Interview first: product, offer, topic, persona, length, format and ratio.
- Cast a fresh creator and the product as kept elements for that ad only, so the face and the product stay consistent across its clips.
- Ratio-matched keyframes through an image model, then Seedance clips, then a stitch with optional B-roll.
- Stateless by design: every run starts blank and casts a new person. Nothing is persisted between runs, which avoids reusing a face you may not want to reuse, and avoids a saved-avatar identity problem.

## Pitfalls

- Asking for more than 12 assets or a clip longer than 15 seconds.
- Writing a cinematic prompt with no opener decision, which is the whole first two seconds lost.
- Reusing a casting photo as a product reference, or the reverse.
- Treating a stateless cast as a saved brand character. It is not; recast deliberately each time.

## Acceptance checks

- Asset count and duration inside the model's limits.
- An opener technique chosen on purpose, with its timing written into the prompt.
- Style pack matched to the request, not defaulted to cinematic.
- Creator and product held consistent across every clip of the one ad.

For the production order and the shot contract these prompts sit inside, see `ai-film-production-system`.
