---
name: threeui-webgl-ui-components
description: How to build the class of UI that ThreeUI ships, one self-contained WebGL or CSS effect per element, isolated in an iframe and configured by message. Covers the shader method (signed distance shapes, ripple and pointer warp, rim light with per-pixel chroma, value noise grain), the effect families worth stealing (liquid metal buttons, constellation and ribbon fields, text on a path, typography vortex, CRT, globe, spark badge, shader CTAs), and the packaging pattern that makes them reusable (raw HTML source, React wrapper, postMessage config bridge, variant adapters, per-component npm subpaths). Use when a page needs one premium shader or glass element, a button or loader that has to feel expensive, a wordmark built from particles, or when deciding whether WebGL belongs on a page at all.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R0-R1"
---

# ThreeUI, WebGL and shader UI components

Source: `MengTo/threeui`, MIT, Copyright (c) 2026 Meng To. Read to code level on 2026-12-25: `README.md`, `package.json`, the catalog (`src/data/shaders.tsx`, 60 renderer imports across 46 effect folders), the component modules (57 `.tsx` files), the raw effect sources including `liquid-metal-button.html` (38 KB, the shader itself), the `neuform-isolated` effect set, the Pro CLI (`packages/cli/src/index.mjs`, `install.mjs`, `oauth.mjs`) and the licence files (`ASSET-LICENSES.md`, `FONT-LICENSES.md`, `THIRD_PARTY_NOTICES.md`). Community edition, v1.2.0: 50 parent components, 111 routes, 141 free variants plus 23 singletons, 164 browse results.

What it is: a catalogue of WebGL and CSS interface elements for React, sold as a browsable product. What it gives us is not the components themselves but the two patterns inside them, a repeatable way to build one premium effect, and a repeatable way to package it so a site can use it without dragging the catalogue along.

## When to use

- A page needs one element that feels expensive: a hero button, a loader, a badge, a wordmark, a CTA, a background field.
- A shader element has to be built from scratch and the question is how to structure it (one canvas, one fragment pass, uniforms in, message out).
- Deciding whether a WebGL element belongs on a page at all.
- Building a component catalogue or demo shell for our own effects.
- Reviewing an effect for cost, accessibility and fallback.

## When not to use

- A page that is not tech, gaming, AI or premium hardware. Shader and WebGL stay on those pages; on a restaurant, a hotel or a service site they read as decoration. The taste-skill effects rule and the effects references decide this.
- A full 3D scene, a product turning in space, a living world. That is `three.js` scene work (the director skill has a 3D stage), not a UI element.
- Motion timing and choreography questions. Use the motion principles skill and the brand motion system skill.
- Anything where a plain CSS transition would do the job. Most buttons are that.

## The shader method, as their code actually does it

The liquid metal button is the clearest example and it is one fragment shader, not a mesh with lighting. Read it as a recipe:

1. **One full-screen quad, one fragment pass.** The vertex shader does nothing but place a plane. Everything else is `precision highp float` in the fragment shader, driven by uniforms: centre, half extent, time, hover 0 to 1, press 0 to 1 (eased), a ripple array of three (centre, start time, live flag), ripple constants (speed, ring width, decay, amplitude, facet depth, facet count, crest sharpness, emission), a pointer uniform (trailing cursor, strength, normalised speed) and its constants, stroke half-width and eight lighting terms.
2. **Shape from a signed distance function.** `sdPill(p, b, r)` gives the pill. The same distance value does three jobs: the mask, the stroke band (`rimBand` on `abs(sd + offset)`), and the coordinate for the lighting, so the rim is computed where the edge is rather than painted on.
3. **Waves that carry the material.** A ripple is `(length(p - centre) - age * speed * facet) / width` with `facet = 1 + depth * cos(count * atan(dy, dx) + age * 2.1 + i * 2.4)`, so the ring is a polygon-ish crest, not a circle, and the wave decays by age. This one line is the difference between "shiny" and "liquid metal".
4. **Light that moves with the pointer.** `pointerW` is a falloff around the trailing cursor; `pointerWarp` returns `normalize(p - pointer) * w * (base + speed * normalisedSpeed)`, which displaces the surface toward the pointer. Speed of the pointer becomes amplitude, which is why it responds to a fast flick.
5. **Chroma along the perimeter.** `perim(d, a, r)` computes arc length around the shape, so a highlight can be placed at a position along the outline and the colour can split across and along it. This is how the rim gets the oil-slick look instead of a single specular dot.
6. **Grain, not noise soup.** `h21` is a hash, `vn` a value-noise interpolation on a grid. The grain is small and constant; the movement comes from the waves and the warp.
7. **State in uniforms, animation in JavaScript.** Hover, press and ripple start are JS numbers eased over time and passed in as uniforms. The shader never reads the DOM and the React layer never touches pixels.
8. **Accessible from the start.** The real element is a `<button>` with a label and `aria-label`, the canvas sits behind it, `:focus-visible` gets an outline, and the label text is real text. A shader button that is only a canvas is a bug.

The CSS-only members of the catalogue use the same discipline with different tools: layered `rgba` panels, `backdrop-filter: blur`, `border-radius: 9999px`, inset borders one pixel in, gradient rings on a rotating conic background, and a dot border built from `radial-gradient` stops. Those are cheap and they ship everywhere; reach for the shader only when the material itself has to move.

## The effect families worth knowing

Grouped as their catalogue groups them. Each is a name to reach for when a page needs that kind of element.

- **Buttons and CTAs.** Liquid metal pill, circle and play variants; shader buttons; rectangle and circle button sets; lumen CTA; and the neuform set: ignition, induction, plasma, tactile, thinking, sliding text, floating dots, dot border, gradient, spinning border, glassmorphism, generate, gradient pill, gradient beam.
- **Background fields.** Constellation field, ribbon field, bell field, warp field, portal field, stream convergence, condensation, liquid form, predictive arc, semantic bloom, woven cloth, elements and generative tree, koi studies, emerald horizon.
- **Type as an object.** Text path studies (outline typeflow, morphing glyph clouds, cloth, ripple, ball), typography vortex, particle wordmark, audio wordmark, gallery heading, article headings.
- **Objects and scenes.** Globe, orbital sphere, energy orb, brand orbs, japanese tower, temple night, laser, sketchbook, sylva living world, bookshelf, gallery, character carousel (filmstrip and wave), dot matrix, data pixel arc, spark badge, uplink loader, CRT, skeuomorphic toggle.
- **Page furniture.** Landing pages (five full heroes), section elements (editorial intro, newsletter footer), animated top dock.

For practical work the transferable shortlist is: liquid metal button, glassmorphism CTA, spinning border, uplink loader, spark badge, constellation and ribbon fields, text on a path, typography vortex, particle wordmark. Those are the ones that read as craft on a tech or premium page rather than as a demo.

## The packaging pattern

This is the part worth copying into our own work, because it is what makes one effect usable on a real site without carrying a catalogue.

1. **The effect is a self-contained HTML document.** Each component owns a raw `.html` source (or an inline template string) with its own styles, shader and interaction code. Nothing is shared, so nothing can break it.
2. **It is isolated.** React renders it in an `iframe` with `srcDoc={source}` and `sandbox="allow-scripts"`. No global CSS collision, no leaked listeners, no shader fighting the page's own scroll.
3. **Configuration crosses the boundary by message.** The parent posts a small object (`{ text, widthUnits, embedded }`), a bridge script inside the frame applies it, and the frame posts back events like `{ type: "activate" }` which the React wrapper turns into the real `onClick`. Text, size and state are data, not props threaded into the shader.
4. **Variants are adapters over the same source.** The circle and play versions patch the original HTML string (a style block, a `body[data-shape]` attribute, a button's markup) and say so in a comment: geometry, finish, outline and naming change, the renderer and the interaction graph stay source-exact. Copy this idea: one shader, several shapes, no fork.
5. **Lazy by default.** Every renderer is `React.lazy()` with a per-component chunk, and the package exposes `@designcodeio/threeui/components/<Name>` so a site imports one component, not the catalogue.
6. **Two Three.js versions are aliased** (`three128`, `three165`) so old and new effect code can coexist while the peer dependency stays on a modern range. Worth knowing when an effect was written against an older three.
7. **The free and paid split is a build-time filter, not a runtime check.** A sync script pulls the Community subset from the private main repo, drops Pro and Beta components before generating the import graph, strips restricted font assets, and writes a report with per-component variant parity. Pro source is delivered by a CLI that authenticates with OAuth and PKCE, stores a refreshable session owner-only, re-checks entitlement on every request, and refuses to overwrite a changed project file without `--force`.
8. **The public boundary is audited.** `audit:public`, a boundary test and a package install smoke test run before publish. Our own version of that habit: before any component or skill leaves the private library, run the filter and the audit, not the eyeball.

## How we use it without shipping the catalogue

1. Decide the element and its job in one line ("the main CTA on the product page reads as machined metal, not a gradient").
2. Budget it: one shader element a page, at most two. It is the page's one big moment or it is nothing.
3. Build it as one self-contained HTML file with one canvas and one fragment pass, uniforms for time, pointer, hover, press and any ripple. Copy the SDF, the ripple facet and the arc-length rim approach rather than inventing a new one.
4. Keep the real control a real element with a real label, and put the canvas behind it. Focus ring, keyboard, touch.
5. Fallback: the same element as a static CSS treatment (gradient fill, inset border, one highlight) for no-WebGL, reduced motion and small screens. The page must be complete without the shader.
6. Cost: cap device pixel ratio at 1.5 to 2, pause the render loop when the element is offscreen or the tab is hidden, render one frame and stop when nothing is moving, and never run a shader on a page that also runs a held scroll stage plus a second pinned section.
7. If the effect is only needed as a shape, use the CSS members of the catalogue's family list instead of a canvas.

## Licence and assets

- Application code, Community component code and ThreeUI-authored Community imagery are MIT.
- Bundled open fonts are under the SIL Open Font License 1.1, and bundled Three.js runtime files are MIT.
- Remote catalogue thumbnails and previews loaded from `threeui.com` are not redistributed by the repo, so we take none of their media.
- Pro implementation source is not published. Nothing here depends on it: the methods above are visible in the Community code.
- We copy patterns, not files. No component source is redistributed into this library or into a client repo.

## Acceptance checks

- The shader element has a real accessible control in front of it, with a label and a focus ring.
- The page is complete with no WebGL, with reduced motion, and on a 390 px screen.
- One effect a page, and it is the page's big moment, not an extra.
- The render loop pauses offscreen and when idle, and DPR is capped.
- Nothing is copied from the catalogue into a project; the pattern is rebuilt for that page.
- If it could have been CSS, it is CSS.

## Credit

Source: https://github.com/MengTo/threeui (MIT, Copyright 2026 Meng To), Community edition v1.2.0, by Meng To and contributors. Live catalogue: https://threeui.com. The reading, the shortlist, the fallback and cost rules, and the "how we use it without shipping the catalogue" section are this library's own.
