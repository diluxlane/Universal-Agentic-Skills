---
name: taste-skill
description: Design and build a website, portfolio or dashboard from a brief and its assets, with a separate copywriting skill, a dealt motion system and a finish gate. Covers how a page's architecture is chosen, how the hero entrance and section reveals are dealt rather than picked, the numbers that keep reveals quiet, the one held moment a page is allowed, the rule that shaders stay on tech pages, the copy tests worth keeping, and the browser checks that decide whether a page is finished. Use when a site has to be designed and built end to end from a brief, when generated pages look templated, when motion feels like a template rather than a page, or when the copy is the weak part.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R0-R1"
---

# Taste skill

Source: `Leonxlnx/taste-skill`, MIT, Copyright (c) 2026 Leonxlnx. Version 2.6, read to code level on 2026-12-25: `README.md`, `skills/taste-skill/SKILL.md` (68 lines), `skills/taste-copywriting/SKILL.md` (30 lines), 17 sub-skills under `subskills/`, 42 reference files under `references/` (686 KB, including `motion.md` 36 KB, `sections-library.md` 66 KB, `gate.md` 51 KB, `photos.md` 37 KB, `architecture.md` 25 KB, `system.md` 24 KB), and the scripts that make it run: `style.mjs` (552 lines, the style dealer), `look.mjs` (531 lines, the browser check), `button.mjs` (76 lines, the isolated button test), `gate.mjs` (the finish gate), plus `inspect.mjs`, `shoot.mjs`, `consistency.mjs`, `motion-lint`, `copy-lint`, `perf.mjs`, `effects.mjs`, `openings.mjs`, `sign.mjs`, `rates.mjs`. 122 MB in total, most of it the asset library and example photography; nothing of theirs is copied into this library.

Two skills in one repo: `design-taste-frontend` (design and build) and `taste-copywriting` (the words, usable alone). The reason to keep both is that this is the only source in this library that treats the words and the motion as dealt quantities with numbers attached, rather than as taste.

## When to use

- A site, portfolio, product page or working dashboard has to be designed and built end to end from a brief and supplied assets.
- A generated page looks generic: correct sections, correct spacing, and still obviously a template.
- Motion on a page needs a decision, not an opinion: what moves, how far, how long, how many things move.
- The copy is the weak part of a build, or a page needs its wording tested rather than rewritten.
- A page has to be judged finished. The gate's checks are the most concrete finish test we have.

## When not to use

- A recreated site or a reel rebuild. Those have their own pipelines in an internal recreation pipeline and the motion skills.
- Backend or data work. This skill stops at the rendered page.
- A one-page internal document, a poster or a print layout. the print layout skill covers print.
- A shader or WebGL element on its own. That is the ThreeUI skill.

## The idea that makes this skill different: things are dealt, not chosen

The skill does not ask an agent to "pick a nice layout". It prints a plan (`.taste-skill/plan.json`) with lines that name exactly one value per decision: one entrance, one heading reveal, one curve, one big moment, one opening, one motion idea, and the effects the page's kind is allowed. The page then carries those values as attributes, and the gate checks that the build did not drift from the deal.

That mechanism is worth copying on its own. A deal removes the failure mode where every section gets the same fade, and it makes "the page looks templated" a checkable defect rather than a matter of taste.

## Architecture before layout

- The page kind decides the architecture: `site`, `product`, `place`, `portfolio`, `software` (marketing) or `dashboard` (a tool). A dashboard starts inside the task; a public page makes the offer and the next step clear in three seconds.
- One subject or one typographic idea dominates the first screen. Prices travel with their terms; controls sit by the result they change.
- A full site or landing page gets at least eight distinct sections including the opening, unless asked for less. Navigation, breaks, notes, credits, dialogs and the footer do not count.
- The stage has to change, not blink. One beat at a time. The held stage keeps still between beats.
- Every resting screen holds one whole thing: a heading, a line of 28 px or more, or a picture whole. A screen that shows the cut foot of one section and the cut top of the next is a defect the gate names (`fragment-screen`).
- No screen after the hero is a picture alone. A full-bleed photograph carries its own line.
- Two product windows, or a window and a photograph, never stand over each other at rest, and two sections' windows keep 40 px of air (`picture-overlap`).

## The motion floor, with its numbers

These are medians measured across 93 to 236 professional sites, which is why they are worth trusting over instinct.

- **The hero entrance.** One move, dealt. The picture settles from 1.05 as it fades in while the headline rises 28 px, the blocks after it 20 px, 60 ms apart, in by about 900 ms, never a bounce. About half of the studied pages have no entrance at all, and a hero that is a scene keeps none because its load motion is the entrance.
- **Reveals.** A reveal takes 600 to 900 ms, travels 14 to 16 px, staggers 60 to 90 ms, and everything arriving on one screen lands within 240 ms. Pictures fade with a 14 px rise over 600 ms and nothing else: no clip, no scale, no parallax unless the page's one motion idea is a picture move.
- **How many sections move.** About a third. Two at least beside the hero, and not all of them: one entrance on every block is the template tell (`motion-same` warns past 70%).
- **One curve a page.** `cubic-bezier(.16,1,.3,1)` or `(.22,1,.36,1)`, expo-out, applied to every move. Never the default `ease`, never linear on an entrance.
- **One direction a page.** Up, or opened in place by the hero. Nothing enters from the side and nothing spins.
- **Hover answers in colour and fill,** 100 to 400 ms. Nothing lifts, nothing casts a shadow. A picture grows 1.02 to 1.06 inside its frame only where the picture is the link; press scales to .97.
- **One move per element.** No reveal inside a block that already reveals, because the travel adds up.

## The one big moment

Every page, quiet ones too, gets one held or scrubbed stage that changes at least half the screen over one to three screens of scroll. Reveals show how a page is built; nobody remembers them.

- The moment shows the beat where the client's offer changes something, with the client's own content: a cancelled slot filled from the waitlist, clay becoming a glazed bowl, a letter arriving.
- It is type or the object itself, lit in place. An interface element is never blown up into a slab.
- A held architecture stage runs two to four screens with a new beat about every screen. A pinned move runs one to three screens, one screen for one gesture. Nothing holds past four screens and no held screen passes without something new.
- The five held moves of the calm sites, with their numbers: a picture in 7 of 12 columns held about two screens with three items passing beside it; an indexed build lighting a step every 0.6 screen while the object takes a layer; up to five full-screen photographs behind the opening, one a screen, each fading in over 600 ms with one statement of at most three lines; a half-screen chapter panel that takes the next chapter's photograph a third of a screen before its words; and a short 2 px line drawn by the scroll from the hero to the first real sentence.
- One a page. A second set piece, if the page is lively, stands in another third of the page with a plain section between.

## Effects are dealt by fit

This is the rule to quote when someone wants a shader on a restaurant site.

- Shaders, canvas, WebGL, print passes and scroll drives belong to tech, software and gaming pages. A place, service or product page is dealt none, including the quiet treatments, because those are shaders too. A hardware page can qualify under `--page tech`.
- Where they are allowed: one live effect, behind the subject, with the photograph left unfiltered. Everything else on the page is flat.
- The named quiet treatments are still WebGL: grain over soft colour, light through slats, engraved lines, a film light leak, a duotone grade. None of them goes on a client photograph.
- The page's one effect and the page's one big moment compete for the same slot. A page does not get both a shader field and a held stage plus a second pin.

## The copy rules worth keeping

The copywriting half is the other distinctive part, because every rule can be checked on a rendered page.

- **Read the hero in three seconds.** Keep approved wording, name the subject, add one fact the picture cannot tell you, use at most one readable paragraph. Cut slogans and setup questions.
- **Let one example carry the idea,** and put prices with their terms where the choice is made.
- **Name the action and the object** on a button, two to four words, and read each label alone. "Send" must send.
- **Say what changed.** Give the smallest fix for an error, name the affected items on a retry, say when the cause or result is unknown, and never assume success.
- **Label scripted demos,** match whole questions including names, offer an example for unknown wording, and distinguish a related match from an answer.
- **Check dates, counts and totals,** and read summaries and copied text alone, keeping who, when, where, price terms and what happens next.
- Plain business English, familiar verbs. The source's German specifics (infinitive button labels, du or Sie, localised dates and prices) are locale detail, not principle.

## The tools, and what each one is for

Read this as a map, not a mandate. We do not install their toolchain into a client project; we take the checks that are cheaper than the mistake.

- `style.mjs` deals a direction from the brief: kind, media type, a short trade description, and it prints one viable draw with its example, viewpoint, position, type treatment and action. `--from` repeats a draw with a different start, `--story` adds full pages, `--sheet` compares openings.
- `button.mjs` builds and renders the main action alone, in 20-odd named shapes, so the button is decided before the page is built.
- `look.mjs` is the browser check: 1440, 390, 1024, 768 and 320 px, plus a reduced-motion and larger-type pass, an overview image, a story strip, CSS breakpoint edges, an asset inspection pass, a motion film, and a scripted task run (tap, type, key, scroll, drag) with a report. It exits non-zero on breakage.
- `gate.mjs` is the finish gate: layout, copy, motion and consistency checks at 1440 and 390 px with a 320 px overflow probe, plus the last performance result. It names failures (`motion-missing`, `motion-same`, `motion-big`, `motion-hold`, `stage-cut`, `wordless-screen`, `fragment-screen`, `picture-overlap`, `ui-text`, `count-text`, `temper`, `deal-drift`) and warns on others. Two to four minutes on a CPU Chrome.
- `inspect.mjs` films held stages as a frame strip. A strip of six frames across every held stage is what you look at before calling a page finished.

## What we take, and what we leave

Take: the deal mechanism, the motion floor and its numbers, the one-big-moment rule, the effects fit rule, the resting-screen and no-empty-screen tests, the copy tests, and the idea that a page is judged by a gate rather than by the builder's opinion.

Leave: the 122 MB of assets and example photography, the Stop-hook plumbing, the German locale defaults, and the assumption that the brief is already right. The design half has no strong point of view: it produces a clean site, not a distinctive one. For a point of view use the antialgorithm skill, the impeccable craft skill, the UI/UX pro skill and the aesthetic critique skill.

## Limits

- No research, positioning or measurement layer. It assumes the offer is settled.
- The tooling is Node 22 plus Chrome, offline, and its checks assume a local build.
- The numbers are measured on other people's sites; they are a floor, not a target to beat.
- Nothing here replaces looking at the rendered page at 390 px on a real phone.

## Credit

Source: https://github.com/Leonxlnx/taste-skill (MIT, Copyright 2026 Leonxlnx), version 2.6. This file is a distillation: the selection, the framing, the "what we take and leave" and the limits are this library's own. 
