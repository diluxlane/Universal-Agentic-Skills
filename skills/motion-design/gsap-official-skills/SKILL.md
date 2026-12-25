---
name: gsap-official-skills
description: The base GSAP layer, taken from GreenSock's own agent skills. Correct API usage for tweens, easing and stagger, timelines and the position parameter, ScrollTrigger start and end, scrub versus toggleActions, pin, batch and containerAnimation, every plugin including SplitText, DrawSVG, MorphSVG, Flip, Draggable, Observer and CustomEase, the gsap.utils helpers, React useGSAP, Vue and Svelte cleanup, and the performance rules. Use whenever GSAP code is written or reviewed, when a scroll scene is built, when a plugin question comes up, or when an animation leaks, janks or fires at the wrong scroll position. Our motion skills sit above this one and supply the taste and the timings.
metadata:
  version: "1.0.0"
  maturity: "L3"
  category: "motion-design"
  permission_class: "R0-R1"
---

# GSAP, official skills

Source: `greensock/gsap-skills`, MIT, Copyright (c) 2026 GreenSock. Read to code level on 2026-12-25: `README.md`, `AGENTS.md`, `skills/llms.txt`, all eight `SKILL.md` files (`gsap-core` 254 lines, `gsap-timeline` 107, `gsap-scrolltrigger` 296, `gsap-plugins` 433, `gsap-utils` 284, `gsap-react` 135, `gsap-performance` 79, `gsap-frameworks` 266), the two Copilot instruction files and the example projects (vanilla, React, Vue, Nuxt). 1,854 lines of skill text, about 250 KB with examples.

This skill is the API floor. It says what the library does and how to call it correctly. It does not say what should move, how long it should take or how a page should feel. That lives above it in the motion principles skill, the LottieFiles motion skill, the brand motion system skill, a site UX/UI and animation guide, the director skill, the reel rebuild workflow and the taste-skill motion rules. Read this one first, then the one that decides the motion.

## When to use

- Any GSAP code is being written, reviewed or debugged, in vanilla JS, React, Vue, Svelte, Nuxt or a plain HTML page.
- A scroll-linked scene, pin, scrub, parallax or horizontal pan is being built.
- A plugin question comes up (text splitting, drawing SVG, morphing shapes, FLIP, drag, smooth scroll, scroll-to, custom eases, physics).
- An animation leaks, runs on detached nodes, fires at the wrong scroll position, janks, or breaks after a font or image loads.
- A framework page needs the correct cleanup path.

## When not to use

- Deciding the timing, easing, choreography or personality of a motion. Use the motion principles skill and the brand motion system skill.
- Deciding whether a page should move at all, or how much. Use the taste-skill motion rules and the fluid interface motion skill.
- Rebuilding a specific reel frame by frame. Use the reel rebuild workflow or the reanimate skill.
- Rendering motion to a video file. Use the motion ad skill, the director skill or the reel pipeline.

## The licence fact that changes how we answer

Every GSAP plugin is free, including commercial use, since Webflow's acquisition of GSAP. Club GSAP is no longer a paid tier. `SplitText`, `MorphSVG`, `DrawSVG`, `InertiaPlugin`, `CustomWiggle`, `CustomBounce`, `GSDevTools` and the rest ship in the public `gsap` package.

- Install with `npm install gsap` and import plugins from `gsap/SplitText`, `gsap/MorphSVGPlugin` and so on.
- Never generate an `.npmrc` with a GreenSock auth token, never point anyone at the private `npm.greensock.com` registry, never tell a client they need Club GSAP for SplitText.
- This corrects our older note in the smooth-scroll and Lenis note, which still describes the "Standard No Charge" licence and treats the bonus plugins as a paid tier. The API in that file stands; the licence paragraph there is out of date.

## The method

### 1. Core tweens

- `gsap.to(target, vars)` animates from the current state to `vars`. `gsap.from()` animates from `vars` to the current state, which suits entrances. `gsap.fromTo()` names both ends and reads nothing from the DOM. `gsap.set()` applies at once.
- Property names are camelCase (`backgroundColor`, `rotationX`, `scaleY`).
- Use the transform aliases, not the `transform` string: `x`, `y`, `z`, `xPercent`, `yPercent`, `scale`, `scaleX`, `scaleY`, `rotation`, `rotationX`, `rotationY`, `skewX`, `skewY`, `transformOrigin`. They apply in one fixed order (translate, scale, rotationX/Y, skew, rotation), which is why they behave the same everywhere, and they stay on the compositor.
- `autoAlpha` instead of `opacity` when an element should leave the page at zero: it also sets `visibility: hidden`, so an invisible button stops catching clicks.
- Relative values work in strings: `x: "+=20"`, `rotation: "-=30"`. Function-based values are called once per target: `x: (i) => i * 50`.
- Directional rotation takes a suffix: `rotation: "-170_short"` takes the short way round instead of 340 degrees the other way.
- `clearProps: "all"` or a list removes inline styles when the tween finishes, so a class can take over.
- Stacking several `from()` or `fromTo()` tweens on the same property of the same element needs `immediateRender: false` on the later ones, or the first tween's end state is overwritten before it runs.
- `overwrite: "auto"` kills only the overlapping properties of other active tweens on the same targets. Use it on hover and pointer-driven tweens.
- Store the return value when playback is needed: `pause`, `play`, `reverse`, `kill`, `progress()`, `time()`, `totalTime()`.

### 2. Timelines and the position parameter

- Sequence with a timeline, never with a chain of `delay`.
- The third argument places a tween: `0` at the start, `"+=0.5"` half a second after the last end, `"-=0.2"` before it, `"<"` at the same start as the previous tween, `"<0.2"` 0.2 seconds after that start, `">"` at the previous end, or a label name with an offset.
- Pass `defaults` into the constructor so every child inherits duration and ease. A timeline's own duration comes from its children, not from the constructor.
- `addLabel()` plus label placement keeps a long sequence readable and lets `play("outro")` jump into it.
- Timelines nest: `master.add(child, 0)`.
- Put ScrollTrigger on the timeline or on a top-level tween, never on a child tween inside a timeline, and never nest a ScrollTriggered animation inside a parent timeline.

### 3. ScrollTrigger

- Register once: `gsap.registerPlugin(ScrollTrigger)`.
- `trigger`, `start` and `end` are written as `"triggerPosition viewportPosition"` (`"top center"`, `"bottom 80%"`), as a pixel number, as a relative value (`"+=300"`, `"+=100%"`), or as `clamp(...)` to keep them inside the page. A function form is allowed and is re-evaluated on refresh.
- `scrub: true` links progress straight to scroll. A number is the catch-up time in seconds, which gives the softer feel. `scrub` and `toggleActions` are alternatives on the same trigger, never both.
- `toggleActions: "onEnter onLeave onEnterBack onLeaveBack"`, each one of `play pause resume reset restart complete reverse none`.
- `pin: true` holds the trigger element. `pinSpacing` defaults to true and adds the spacer that stops the layout collapsing. Animate children of the pinned element, not the pinned element itself.
- `ScrollTrigger.batch()` gives one trigger per target and delivers their callbacks in a batch, which is the clean way to reveal a row of cards that enter together. Its callbacks receive `(targets, scrollTriggers)`, unlike normal callbacks.
- Horizontal pan: pin the panel, animate the inner track's `x` or `xPercent` with `ease: "none"`, and give any nested trigger `containerAnimation: thatTween`. The `ease: "none"` is not a preference, it is what keeps scroll position and horizontal position in step. Pinning and snapping are unavailable on a containerAnimation trigger.
- A third-party smooth scroller needs `ScrollTrigger.scrollerProxy()` plus a listener that calls `ScrollTrigger.update`. GSAP's own ScrollSmoother needs neither.
- `ScrollTrigger.refresh()` after anything changes layout: fonts, images, injected content, an accordion. Viewport resize is handled automatically with a 200 ms debounce.
- Create triggers in page order, top to bottom. When creation order cannot match page order, set `refreshPriority` so refresh runs in page order, because pin spacing depends on it.
- Kill on teardown: `ScrollTrigger.getAll().forEach(t => t.kill())` or by `id`.
- `markers: true` while building only.

### 4. Plugins

- Register every plugin used, once, before use, at module top level. In React, register at app level, never inside a component that re-renders.
- `ScrollToPlugin` animates the scroll position itself (`scrollTo: { y: "#section", offsetY: 50 }`).
- `ScrollSmoother` needs the `#smooth-wrapper` and `#smooth-content` structure and ScrollTrigger registered first.
- `Flip`: `Flip.getState()`, change the DOM, then `Flip.from(state, vars)`. `absolute`, `nested`, `scale` and `simple` decide how faithful the flip is.
- `Draggable` with `type: "x,y"`, `bounds`, `inertia`. `InertiaPlugin.track()` plus `inertia: { x: "auto" }` carries a velocity into a normal tween.
- `Observer` normalises touch, pointer and wheel into direction callbacks, which is the right tool for swipe and gesture logic that should not read scroll position.
- `SplitText.create(target, { type, mask, autoSplit, onSplit })` splits into chars, words and lines. Split only what animates. `mask: "lines"` wraps each line for reveal work. `autoSplit: true` with an animation returned from `onSplit()` re-splits after fonts load or a width change and keeps the animation in sync. Set `aria: "auto"` (the default) so screen readers still read the label, and disable kerning shift on char splits with `font-kerning: none`.
- `DrawSVG` animates the visible stroke segment (`"0% 100%"`), so the element needs a real stroke. `MorphSVG` converts primitives with `convertToPath()` and takes `shape`, `type: "rotational"`, `map`, `shapeIndex`, `smooth` and `curveMode` when the default morph looks wrong.
- `CustomEase.create(name, path)` takes a cubic bezier or normalised SVG path when a documented ease will not do. Try the documented eases first.
- `gsap.quickTo()` is the correct tool for a value that updates every pointer move: one tween reused instead of a new tween a frame.

### 5. gsap.utils

Pure helpers, no registration. Most of them take the value as the last argument and return a function when it is omitted, which is how you clamp, map or snap many values with one config.

- `clamp(min, max, value)`, `mapRange(inMin, inMax, outMin, outMax, value)`, `normalize(min, max, value)`.
- `random(min, max, true)` returns a reusable function, unlike the others, where you pass `true` as the last argument.
- `snap(increment, value)`, `wrap(min, max, value)`, `pipe(...fns)`, `toArray(selector)`, `selector(scope)`, `interpolate()`.

### 6. React

- Use `useGSAP()` from `@gsap/react` rather than `useEffect()`. Register it: `gsap.registerPlugin(useGSAP)`. It cleans up animations and ScrollTriggers on unmount by itself.
- Pass `scope: containerRef` so `.box` only matches inside that component, and use `contextSafe()` for anything created in a later event handler so it still gets reverted.
- When `@gsap/react` is not available, `gsap.context()` inside `useEffect` with `return () => ctx.revert()` is the fallback, and the `revert()` is not optional.
- `revertOnUpdate: true` reverts and rebuilds on a dependency change.
- Never call `gsap` or `ScrollTrigger` during server render. Everything stays in the client lifecycle.

### 7. Vue, Svelte and the rest

- Create in `onMounted` / `onMount`, revert in `onUnmounted` / `onDestroy` with `gsap.context()` scoped to the component root.
- Scope selectors to the component. A bare `.box` in a component library matches every other component's box.
- Register plugins once per app, not per component.

### 8. Performance

- Animate transform and opacity. `width`, `height`, `top`, `left`, `margin` and `padding` force layout.
- `will-change: transform` only on elements that actually animate, never site-wide.
- Use `stagger` instead of many tweens with hand-written delays.
- `quickTo` for pointer-follow values, one reused tween.
- Kill or pause offscreen work; do not leave a hundred triggers running on a page nobody is looking at.
- `pin` promotes the pinned element, so pin only what needs it, and refresh only when layout really changed.

### 9. Reduced motion

`gsap.matchMedia()` runs setup only while a query matches and reverts everything it created when it stops matching. Use it for breakpoints and for `(prefers-reduced-motion: reduce)`, where the animation either disappears or becomes `duration: 0`. Do not nest `gsap.context()` inside matchMedia, because matchMedia already makes a context. `mm.revert()` on unmount. `gsap.matchMediaRefresh()` re-runs the handlers after a control toggles.

## The overlay on top of the official rules

The official skills stop at correct API use. On practical work these are also true:

1. **Complete without script.** Every animation's finished state is what a visitor sees with JavaScript off, with reduced motion on, and in a still. Nothing is invisible by default and faded in by a library.
2. **One big moment a page.** A held or scrubbed stage that changes half the screen over one to three screens of scroll. Everything else is a reveal with a small travel.
3. **No bounce or overshoot on a reveal.** Expo-out style curves, 600 to 900 ms, 14 to 16 px of travel, 60 to 90 ms of stagger. The numbers and the reasoning are in the taste-skill motion rules and the motion principles skill.
4. **Reveals are not the show.** If a section only fades up, it did not earn a ScrollTrigger. Use one `IntersectionObserver` for the plain reveals and reserve GSAP for the sequenced, pinned or scrubbed work.
5. **Smooth scroll.** Lenis plus the ScrollTrigger handshake (`lenis.on('scroll', ScrollTrigger.update)`, `gsap.ticker.add`) is written out in the smooth-scroll and Lenis note. Keep that pattern; do not re-derive it here.
6. **Cleanup is part of done.** On every framework page the context is reverted on unmount, and on a plain page the triggers are killed before a re-init.

## Pitfalls we check before shipping

- A ScrollTrigger on a child tween inside a timeline.
- `scrub` and `toggleActions` on the same trigger.
- A horizontal pan tween without `ease: "none"`.
- No `ScrollTrigger.refresh()` after fonts, images or injected content, so pins land in the wrong place.
- Triggers created out of page order without `refreshPriority`.
- `from()` stacked on the same property without `immediateRender: false`.
- Selector text without a scope in React, Vue or Svelte.
- Missing `ctx.revert()` in an effect cleanup, so tweens keep running on detached nodes.
- Animating `left`, `top`, `width` or `height` where `x`, `y` and `scale` would do.
- `markers: true` left in a build that shipped.
- A plugin imported but never registered, which fails silently as "not a function".

## Acceptance checks

- The finished state is the no-script state.
- Reduced motion is handled through `matchMedia` or an equivalent guard.
- Every ScrollTrigger has a trigger, a start and an end that make sense in page order.
- Every animation is killed on unmount or teardown.
- Only transform, opacity, clip and filters animate.
- Pointer-driven values use `quickTo`.
- No plugin, ease or pattern here is invented: it is in the official skills or the GSAP docs.

## Credit

Source repo: https://github.com/greensock/gsap-skills (MIT, Copyright 2026 GreenSock). Eight skills by the GSAP team, plus their `llms.txt` index, `AGENTS.md` conventions and example projects. This file is a distillation for this library: the structure, the house overlay, the pitfalls list and the acceptance checks are this library's own. GSAP itself: https://gsap.com/docs/v3/.
