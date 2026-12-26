---
name: contentskills-production-system
description: A complete short-vertical-video production system: language decided before a word is written, the storyboard standard that enforces visual density and pace, reference analysis by contact sheet and measured pace, the 100-hook library with the first-three-words test, per-platform post writing, the post grader, the draft-still-then-animate route with a pre-animate QA gate, provider routing that never hides a swap, and the spend ledger with hard caps. Use when producing a narrated or edited vertical video at volume, when a reference has to be copied in look and pace, when hooks or platform copy are needed, or when generated footage has to stay inside a budget.
metadata:
  version: "1.0.0"
  maturity: "L3"
  category: "video-production"
  permission_class: "R0-R2"
---

# ContentSkills, the production system

Source: `blotato/contentskills`, MIT, Copyright (c) 2026 Blotato. Read on 2026-12-26: the 24-skill catalogue with every description and heading set (4,127 lines of skill text), and in full `make-video` (462 lines), `generate` (200), `viral-hooks` (283), plus the rules sections of `apply-graphics`, `post-writer`, `post-grader`, `reverse-engineer`, `quality-check`, `sound-design` and `repurpose`. The repo also ships a hosted web app and a theme library (1.4 GB with media); those are recorded as software, not here.

This is the most complete of the set, and the parts that transfer are the standards: how many visuals a beat needs, how fast a cut has to land, how a reference is measured, and how spend is capped.

## When to use

- Producing narrated or edited vertical video at volume, where consistency across a series matters.
- Copying a reference's look and pace rather than its content.
- Writing hooks, platform copy, carousels or a repurposed thread from one piece of content.
- Generating footage on a metered provider where a runaway loop would cost real money.

## When not to use

- A one-off ad script with a person in it. Use the varg or Machina entries.
- Anything where the person wants to shoot it themselves.

## Language first

- A video has one language: narration, titles, captions and every word drawn on screen. Decide it before writing a line.
- Find it in this order: what the person said for this video, the language of the script or footage they gave, their saved default, the language they are writing in. Never guess from a name or a country.
- Write the code into the storyboard (`en-US`, `en-GB`, `pt-BR`, `es-MX`, `fr-FR`, `ja-JP`, `zh-CN`, `hi-IN`), so the project does not change when the default does.
- A talking-head clip is the exception: nothing precedes transcribing it, and the graphics follow the language of the transcript that comes back. If the transcript is plainly another language heard as English, say so once and re-run the draft in the right language.

## The storyboard standard

1. **Lots of visuals by default.** Most beats show a picture that explains the line: chart, 3D scene, lottie, drawing, UI. A shot storyboard with fewer than half picture shots fails its own check; a plan with fewer than a third picture beats fails. Text-only is allowed only on the person's word.
2. **Start from the ideas, not the library.** For each beat decide its kind first (big text, just talking, a picture that explains), then which piece draws it, then plan the story sounds: risers into reveals, hits on the big line, silence before a punchline.
3. **Audition 2 to 4 candidates and pick by looking.** Put real content in, draw stills side by side, keep the one that reads fastest on a phone, and record what was tried and why the winner won.
4. **Every beat has a job**: hook, proof, demo, contrast, turn, payoff, ask. If a visual does not make the spoken point land faster than the words alone, cut it.
5. **Contrast between neighbours**: consecutive beats differ in layout, scale, colour or direction of motion. Strongest visual on the strongest line.
6. **Pace**: something changes every half second to a second, on stressed words, and nothing sits still for more than about a second. In a shot video that means one shot per phrase, not per sentence, about 1 to 1.5 seconds, hard cuts inside a sentence with no transition, timed beats inside every shot (a stamp, strike, chip, tick or counter on the key word), and no lead-in silence so each shot opens on its first word. One scene per sentence at 2.4 seconds reads far slower than a fast-cut reference.
7. **True data.** Numbers come from the script or from the project itself. Never invent figures; if the person asks for made-up ones in their own video, do it only where asked and record it as a note in the project.

## Copying a reference, in look and pace

- A reference sets the look and the pacing. Reading its script is not enough; analyse it visually.
- Video: contact sheets at least 2 frames a second plus every shot change (`ffmpeg -vf "fps=2,scale=270:-1,tile=6x4"`), then step through the first six seconds at 6 fps to see what lands on which word.
- Write down, beat by beat: backgrounds and colours, type (font, weight, case, size, placement), caption style and keyword highlighting, layouts, each graphic and what it shows, transitions and where they land, and the cut rate.
- Measure the pace numerically: words per second, first word, visual hits per second, longest still stretch.
- Then compare: our visual hits per second and longest still stretch must be within about 20% of the reference's before the storyboard goes to the person.
- Copy structure and look, never wording or identity.

## Hooks

- A library of 100 frameworks in 13 categories: receipts, contrarian, negative frame, stolen lessons, curiosity gap, listicle, insider, audience callout, question, transformation, speed, urgency, confession.
- Pick by angle, not by taste. A result or number points at a receipt; a strong opinion at contrarian or myth-buster; a common mistake at negative frame; a copied tactic at stolen lessons. When in doubt, receipt, contrarian and stolen lessons have the highest ceiling.
- Fill placeholders with real specifics: a real number, a real name, a concrete result. Generic fills kill the hook.
- Run the first-three-words test: read the first three words alone and ask whether they create curiosity, surprise or pull.
- Hold target: 50% retention through the first six seconds is what gives a short-form video a real chance.

## Generated footage, drafted cheaply

- Draft a still on a cheap model, show it, run a pre-animate quality check, and only then pay to animate. If a check fails, stop and report; do not spend on video.
- Route to the lowest-cost provider that runs the model well, and never hide a provider swap: say which route ran and why, and ask before falling back to a second account.
- Seedance 1.0 accepts 5 or 10 second clips only. Default to 10, round any other request and say so.
- The still defines the aspect ratio and the resolution. Generate at 1080x1920; a sub-1080p clip is unpublishable on TikTok and Reels, so dropping resolution is wasted money, not a saving.
- Use the text-capable image model whenever the frame has readable text, a sign, a poster or an app UI.

## Spend discipline

- A ledger entry for every generation, written the moment the provider accepts the job, at the quoted cost, and settled to `done` at the billed cost or `failed` at zero.
- An entry left `submitted` still counts toward the caps until it is looked up and settled. That is the rule that stops a lost job from silently eating the budget.
- Two caps, editable, checked before every paid run: quote credits, dollars and remaining budget, then wait for an explicit go.

## Platform copy and grading

- Post writer holds per-platform constraints and writes in the person's voice from a brand brief, opening every draft with a hook from the library.
- Post grader returns a score out of 10 with what would raise it, and refuses to flatter.
- Repurpose turns one piece into three LinkedIn posts, five X posts in a thread and two short-form scripts.
- Reverse engineer is the frame-by-frame study: draw the frames, measure, look at every frame, report, then state what to take and what never to take.

## Pitfalls

- Writing the storyboard before deciding the language, then translating it.
- One scene per sentence and calling it paced.
- Reading a reference's script and guessing its look.
- Animating a still nobody approved.
- Leaving a `submitted` ledger entry unsettled, then wondering where the budget went.

## Acceptance checks

- Language decided and written into the storyboard before any copy.
- Picture beats at or above the density floor, and each beat has a named job.
- Reference measured, and our pace within about 20% of it before review.
- Hooks filled with real specifics and passing the first-three-words test.
- Still approved, QA gate passed, budget quoted, before any animation.
- Ledger settled, and the delivery in the right language with captions inside the safe zone.
