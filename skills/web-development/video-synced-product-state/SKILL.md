---
name: video-synced-product-state
description: Let the hero film drive the product instead of a scroll trigger: a timestamp table maps points in the video to products, a requestAnimationFrame reader of the video's current time swaps the card, the price and the page accent in step with the footage, and one data map feeds the card, the grid and the cart. Use when a product site should change state with its own hero video, or as a small reference for how little code a premium single-page shop needs.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "web-development"
  permission_class: "R0-R1"
---

# Video-synced product state

A hero film already carries attention and timing. If the site also changes product, price and colour with it, the page feels directed rather than assembled, and no scroll library is needed. This is the pattern, plus the two defects to fix when reusing it.

## When to use

- A brand or product page has, or will have, a short looping hero film.
- There are two to five variants (flavours, colours, models) that should take turns without a carousel.
- The page must stay static HTML, CSS and JS with no build step.

## When not to use

- There is no film, or the film cannot loop cleanly.
- The user cannot autoplay muted video (data-saving modes, some in-app browsers).
- The variants need real product data from a backend.

## Inputs

- The looping film, its duration, and the exact second each variant appears.
- One record per variant: name, price, one-line description, accent colour.
- A poster frame and two image sizes per variant.

## Prerequisites and tools

- Tools: any editor and a browser; no framework.
- Permission class: R0-R1.
- Requires: none.

## Procedure

1. Write the data first: an object keyed by variant slug with name, price, accent and blurb, and a timeline array of `[startSeconds, slug]` pairs covering the whole loop.
2. Read the clock. In a `requestAnimationFrame` loop, take `video.currentTime`, pick the last timeline entry whose start has passed, and call `show(id)` only when the id changes.
3. Swap with a transition, not a flash: fade and translate the card out over about 200 ms, swap the image, name and price, then fade back; set the page accent colour on the same change so the film's cut and the page's colour move together.
4. Build every surface from the same map: the hero card, the product grid and the cart all read one object, so they cannot disagree.
5. Guard the loop: skip the work when the video is paused, resync on `timeupdate` after a seek or a stall, and restart playback when the tab becomes visible again.
6. Serve one well-encoded file, or choose the source in JS with `matchMedia`. A `media` attribute on a `<source>` inside `<video>` is ignored by browsers; it only works inside `<picture>`.
7. Announce changes politely: the card is `aria-live="polite"`, and the cart count updates in a status region rather than moving silently.
8. Respect reduced motion: with `prefers-reduced-motion`, drop the card transitions and let the film sit on its poster.

## Outputs

- A page where product state is a function of video time.
- One data map driving card, grid and cart.
- A short note on the video's encoding and poster.

## Acceptance checks

- Changing the timeline is data-only; no code edit is needed to add a variant.
- The card, grid and cart never disagree about a price.
- The chosen video source actually loads on a narrow viewport.
- The page is usable with autoplay blocked: the first variant is visible and the grid still works.

## Limitations

- Video time drifts from visual content if the film is re-cut without updating the timeline.
- Autoplay policies can block the film; the page must still make sense.
- A long film is a heavy download; this pattern needs a short, well-compressed loop.
- Not a substitute for real product data or a cart backend.

## Sources

- Huely, `gireeshkumarreddy/huely` — https://github.com/gireeshkumarreddy/huely — a three-file static product site (2026-12-14) read as a technique reference (2026-12-24). No licence file: the technique is described in original words; its code, images and video are not copied.

See `references/` for the pattern and the two defects, and `LIMITS.md` for scope and change history.
