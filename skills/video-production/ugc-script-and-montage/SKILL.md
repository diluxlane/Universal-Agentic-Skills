---
name: ugc-script-and-montage
description: A script-first method for organic AI UGC ads, plus the montage engine that matches a competitor's pacing. Covers the causal angle sentence, the modular Hook 0-3s x Body 3-24s x CTA 24-30s test matrix, the 2.5 spoken-words-per-second budget with per-model word ceilings, the ten-gate anti-slop audit that fails closed, AI presenter versus real footage routing, the reference analyser that extracts cuts per 10 seconds and pause length from a competitor, the edit.json montage schema, ASS and HTML caption renderers, the 9:16 safe zone in pixels, and the loudness targets. Use when writing or auditing a UGC ad script, when a competitor's edit rhythm has to be matched, or when clips have to be assembled into a native-looking vertical ad.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R2"
---

# Machina UGC, script first, then montage

Source: `machina-exm/machinas-ugc-studio`, MIT, Copyright (c) 2026 Machina. Read on 2026-12-26: all four skills (`skills/ugc-scriptwriter/SKILL.md` in full, `ugc-montage`, `ugc-teardown`, `ugc-ref-prompt`, 451 lines between them), the `scripts/` entry points (`analyze_ref.py`, `montage.py`, `render_overlay.mjs`) and the source repo's references/editing-guide.md file. The repo also ships a local studio app; that part is recorded in the software section, not here.

## When to use

- Writing or auditing a UGC ad script that has to sound spoken, not written.
- Building a test matrix where hooks swap over one body.
- Matching a competitor's edit rhythm before cutting your own version.
- Assembling clips into a native 9:16 ad with captions that sit where the platform puts its buttons.

## When not to use

- Generating the clips. That is the varg or realism entries.
- A non-UGC video: podcast, product film, explainer.
- Organic short-form video for a business that is not an ad: `short-form-video-marketing`.

## Script rules that decide quality

1. **Define job and awareness before a word is written.** A reach clip is built for watch time and shares; a commercial clip is built for one next action. The opening must match the awareness stage: unaware, problem-aware, solution-aware, product-aware.
2. **Write the body first, then the hooks.** Nail one causal claim, `symptom -> root cause -> root solution -> mechanism -> proof -> CTA`, then harvest the strongest reversal, receipt or demonstration into the first three seconds so the hook pays off in the body.
3. **Modularise before scaling**: Hook `0-3s` x Core Body `3-24s` x CTA `24-30s`, tested as 3 hooks x 1 body x 2 CTAs, one variable per round. The handoff at 0:03 has to accept any of the three hooks into the same body clip.
4. **Steal structure, never wording or identity.** Take beat timing, hook mechanics, cut rhythm and objection framing from winners; rewrite every word, persona and claim.
5. **Match the presenter to the claim.** An AI presenter can explain a mechanism, compare options, bust a myth or recommend a gift. Where the sale depends on texture, fit, taste, skin transformation or live app UI, route those beats to real or verified product footage. Never fabricate lived-experience testimony.
6. **Budget dialogue at about 2.5 spoken words per second.** Hard ceilings: a 10-second modular clip is 20 to 25 words, a 30-second one-shot is 65 to 75.
7. **Fail closed.** Run the ten-gate audit before returning a script, and fix failures silently.

## The ten audit gates

1. Zero warm-up. The first line starts in the hook, no "hey guys".
2. Word count and words-per-second inside the model's ceiling, lower on heavy demo beats.
3. Every consequential claim has an adjacent proof receipt: a demo, a concrete figure with context, a verified review.
4. Zero AI ad slop: no "game-changer", "say goodbye to", "unlock your potential", "elevate your routine", "are you tired of". Buyer vocabulary from the research goes in instead.
5. Hook-to-lead congruence: beat 2 pays off or deepens beat 1 without repeating it.
6. Product in hand before the CTA.
7. Lip-sync and breath cleanliness: short clauses of 6 to 14 words, contractions, no tongue twisters, no spelled-out URLs.
8. Clip-boundary integrity: each 10-second clip ends on a complete phrase with about 0.5s tail, so an `@audio`-locked cut lands clean.
9. Honest presenter routing: no fabricated testimony from a synthetic presenter.
10. One executable CTA: one verb, one destination, one believable first win.

## The script deliverable

Per script: a production header (archetype, awareness stage, asset job, the causal angle in one sentence, target model and clip plan, word count against the ceiling, evidence routing), a second-by-second beat sheet with verbatim dialogue, a visual and camera cue, the on-screen text beat, and the proof object and routing, then a swap pack of 3 ranked hooks scored out of 35 and 2 CTAs (one organic soft, one direct-response first-win).

## Matching a competitor's edit

`scripts/analyze_ref.py <video> --out-dir ref-study/comp-1/` writes `pacing.json`, `report.md` and extracted frames. From it, record:

- Duration, resolution, fps, loudness in LUFS, detected scene cuts, `cuts_per_10s`, average and median shot length, and `silencedetect` speech and pause metrics.
- Caption look from the frames: rounded sans or classic sans, sentence case or lowercase, colour and stroke, y-position, words per line (usually 3 to 4).
- Emoji density: typically one hook callout or one or two inline accents, never every line.
- Target rhythm: `cuts_per_10s`, and `max_pause_s` around 0.30 to 0.45 before cutting.

## The montage engine

`scripts/montage.py --config edit.json` with two renderers:

- `--renderer ass` writes balanced TikTok-native ASS captions (white bold, crisp black outline) and burns them with ffmpeg. No browser needed.
- `--renderer html` renders transparent PNG frames through `render_overlay.mjs` and `templates/captions-native.html` for full-colour emoji and optional cards, then composites over the normalised 1080x1920 video.

Flags that matter: `--trim-silences` cuts internal dead air longer than `max_pause_s`; `--max-pause 0.35` tightens to a fast competitor's rhythm; `--no-captions` assembles without subtitles.

Numbers baked into the repo:

- Captions sit inside the middle 880px of a 1080x1920 frame, at about y 1380 to 1450, clear of the right-hand buttons and the bottom description.
- Every clip is trimmed and levelled to about -14 LUFS, with true peak at or under -2 dBTP.
- Background music is levelled to -22 LUFS and sidechain-ducked under speech.
- Silence trimming runs on the source clip's frame grid so audio and video never drift.

## Pitfalls

- Three cosmetic rewrites of one script instead of three genuinely different archetypes.
- Writing hooks first and inventing a body to fit them, which is where the unsupported claim comes from.
- Copying a winner's wording because the structure worked.
- Captions in the bottom third where the platform UI sits.
- Shipping without inspecting the verify keyframes and the loudness reading.

## Acceptance checks

- One causal angle per script, in one sentence, and three distinct archetypes across the set.
- Word count against the model's ceiling stated per clip.
- All ten gates passed, with the audit summary attached.
- Proof beside every claim, and physical claims routed to real footage.
- Reference study done before cutting, with `cuts_per_10s` and `max_pause_s` recorded.
- Captions inside the safe zone, loudness near -14 LUFS, true peak at or under -2 dBTP, and the keyframes inspected.
