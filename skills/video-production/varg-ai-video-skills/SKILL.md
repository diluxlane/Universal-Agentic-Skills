---
name: varg-ai-video-skills
description: The full varg video skill set, 85 skills from vargHQ read to code level: the varg API surface (models, prices, job polling, idempotency, spend rules), stills-first production gates, AI UGC ads with a locked creator and product label, the three-layer hook system with 20+ hook types, TikTok Shop compliance, ecommerce ad edits in FFmpeg, captions, overlays, titles and transitions with exact presets, Kling 4 and Seedance prompting, character consistency, media judging and ad variant testing. Use for any AI video or UGC ad request, when quoting or spending credits, when a hook or script has to be written, when footage has to be cut to 9:16 with captions, or when a generated clip has to be judged before delivery.
metadata:
  version: "1.0.0"
  maturity: "L3"
  category: "video-production"
  permission_class: "R0-R2"
---

# varg video skills, 85 of them

Source: `vargHQ/skills`, MIT, Copyright (c) 2026 vargai Inc. Read on 2026-12-26: the whole 85-skill catalogue (name, description and section headings for every `SKILL.md`, 13,619 lines of skill text in total), and in full `varg-ai` (408 lines), `ai-ugc-ad-video` (105), `product-video-hooks` (111), `short-form-ffmpeg-cookbook` (90, every command), `varg-video-prompting`, `varg-consistent-characters`, `video-script`, `kling-4-prompting` (254), `ecommerce-video-ads`, `tiktok-shop-video` and `media-judge`. The remaining skills were read at catalogue and heading level, with their parameters taken from the sections that carry them. Nothing here was run: the cost figures are the repo's own published numbers, not measurements made here.

The 85 skills are not 85 separate things to learn. They are one production system with a tool surface, a set of gates, a prompt method per model, an edit chain, and a judging pass. That is how this entry is organised.

## When to use

- Any request to make an AI video, UGC ad, product video, reel, music video, character clip, caption set or title sequence.
- Deciding which model to use for a shot, and what that shot will cost before it is generated.
- Writing the first three seconds of a product video, or a full script with timings.
- Cutting real or generated footage to 9:16 with burned captions, ducked music and a loudness target.
- Judging a finished AI clip before it goes to the client.
- Anything TikTok Shop, Meta ads or FTC claims touch, where the rules decide the script.

## When not to use

- Our own reel pipeline and the motion graphics rebuild work. Those are `motion-graphics-animation` entries, and they do not need credits.
- A site recording or showcase video: `site-recording-method` and `site-media-encoding`.
- Colour grading and voice mastering of real footage: `colour-grading-and-voice`.

## The tool surface

Everything runs through one API key on `api.varg.ai`, REST v2, with an MCP server at `mcp.varg.ai/mcp` as the alternative.

- `POST /v2/video`, `/v2/image`, `/v2/speech`, `/v2/music`, then `GET /v2/jobs/JOB_ID?wait=30` until `status` is `completed`, `failed` or `cancelled`. The file is at `output.outputs[0].url`.
- `POST /v2/estimate` prices a request with the same body as the generation call and creates nothing.
- `POST /v2/ffmpeg` runs cuts, joins, captions and resize on a URL without downloading.
- `GET /v2/billing/balance` returns credits, 1 credit is $0.01.
- Send an `Idempotency-Key` on every paid create. A create that got no answer is resent with the same key, which returns the same job instead of charging twice.
- Never resubmit because a poll failed or timed out. The job is still running and already charged. Read the same job id later.
- If a poll answers in under 2 seconds and the job is still running, sleep 3 seconds before the next one. Stop at about 15 minutes and keep the id.

Model facts that change the call (October 2026 prices in the repo):

| Need | Model | Credits per 5s at 720p | Duration limits |
|---|---|---|---|
| Hero video, references, native audio | `seedance_2_5` | 210 | integer 4 to 30s |
| Best value text or image to video | `wan_3` | about 50 | 2 to 30s |
| Longest single take with sound | `happy_wan` | 50 | 2 to 45s, up to 50 image refs |
| Multi-shot, 30s | `kling_v4` | 82 | 3 to 30s |
| Cheapest multi-shot with sound | `muse_video_2` | 40 | 4 to 30s |
| Drafts only | `minimax_h3_max_turbo` | about 20 | 4 to 30s |
| Images, lettering, transparent PNG | `nano_banana_3` | 5 (1K), 7 (2K), 15 (4K), 41 (8K) | n/a |
| Dense text in an image | `gpt_image_2_6` | 3 to 6 | n/a |
| Fastest image, one-change edits, 10 refs | `flux_3_1_image` | 3, fast variant 2 | n/a |
| Voice | `eleven_v4` | 8 per 1,000 chars, turbo 4 | n/a |
| Talking head | `veed_fabric_1_0` | 160 to 470 | n/a |

- `veo_3_1` takes only 4, 6 or 8 seconds. `kling_v2_5` takes only 5 or 10. Getting this wrong wastes the call.
- One image in a video call is the first frame. Several images are references, and only the reference-capable models accept them (`seedance_2_5`, `seedance_2_6`, `wan_3`, `happy_wan`, `muse_video_2`, `pixverse_v7`, `flux_3_1_video`, `kling_v4`, `omni_flash_1_1`, `grok_imagine_1_5`, `minimax_h3_max`).
- Native audio over REST is `"audio": true`. Provider options must be namespaced (`providerOptions: { varg: { fal: { ... } } }`); a flat object is silently dropped and the video comes back silent.
- Identical prompt plus identical parameters is a free cache hit. When iterating, keep the unchanged prompt byte for byte and never clear the cache.

## The money rules

- Price first with `/v2/estimate`, quote dollars first and credits in brackets ("$2.12 (212 credits)"), and get a yes before spending.
- Make something with what is in the balance before asking for money. A new account has $2.00: three 5-second `wan_3` clips plus a voiceover plus the join is about 160 credits.
- A 402 carries `error.details.top_up_url` and `error.details.alternatives`, up to three cheaper models priced for that exact request. Offer them; never swap models without asking.
- Draft on the cheap models at 720p, render 1080p only for the final.
- A job the balance cannot cover is refused and not charged. A cloud render that stops midway with `insufficient_balance` keeps and charges the steps that ran; `POST /v2/jobs/JOB_ID/retry` reuses the cached steps free after a top-up.

## The production method

Every skill in the repo follows the same order, and it is the reason the output is usable.

1. **Ask the few questions that change the rules**, then default the rest: where it runs, the product facts, what assets exist, the budget.
2. **Facts before pictures.** A product truth sheet written letter by letter from the label, or a sourced fact sheet for an explainer, checked by a fresh critic pass before anything is generated. If the label is unreadable in the reference photo, the model invents text and the ad is dead.
3. **Stills first, approval, then motion.** Every video skill generates the key stills, shows them, and only then spends on video. This is the single biggest cost control in the repo.
4. **Lock what must not drift**: face, wardrobe, product label, room, light. One image per thing that changes; the same creator reference on every shot; never hop models mid-ad.
5. **Reject pass** against the references before the edit: jaw and freckles, label letter by letter, product shape, hand count, lip-sync drift. Regenerate the failure; never patch it with a caption.
6. **Edit with code**, FFmpeg or HyperFrames or Remotion, then caption, then label.
7. **Judge** with `media-judge` before delivery.

### AI UGC ads

The repo's alternative to Arcads, and the most directly useful part of it.

- **Cast for the claim.** Age written as a number that matches the claim, room that matches the problem (energy in a kitchen at 6am, sleep in a dark bedroom, bloating at a bathroom mirror, joints on stairs, private things in a car). Real skin wording: freckles, visible pores, a small blemish, flyaway hairs, no retouching.
- **Formats**: yapper 30 to 60s, end-of-day vlog 15s, unboxing with the product by second 2, street interview, in-car, podcast clip.
- **Script**: every spoken line inside the video prompt with timings, 60 to 75 words for 30 seconds, never over 85. Open on the most embarrassing version of the problem or mid-motion with a throwaway line. Written-in stumbles. One CTA at the end.
- **Shot prompt blocks**: TALENT, PRODUCT with the label spelled in order, LOCATION, LIGHTING (one condition), FRAMING, beats with dialogue, PERFORMANCE, CAMERA CHARACTER, POSITIVE LOCKS. Camera flaws that sell realism: handheld tremor, autofocus hunt, rolling shutter, sensor noise, mild wide-angle distortion at arm's length, a breath or a swallow between lines, phone-mic audio.
- **Rules that decide the script**: an AI creator may demo and state facts, never a first-person testimonial or a result ("I used it for two weeks"). FTC bans fake testimonials including AI ones, up to $53,088 per violation; New York requires a synthetic-performer disclosure; TikTok Shop bans AI voices as presenter, so TikTok Shop work goes to `tiktok-shop-video` instead.
- **Label it**: TikTok's AIGC toggle resets on duplicated campaigns, so it has to be re-set; keep the generation logs.

### Hooks, the first three seconds

- Three layers that must agree: what is on frame at 0:00, one spoken line of 6 to 8 words, and a text overlay of 8 words or fewer inside the safe zone.
- 20+ types with the stage of awareness each fits: callout, payoff first, problem and fix in one shot, late discovery, compliment then reveal, gratitude, confession, negative warning, exposing or testing, hidden culprit, price anchor, newness, reply to a comment, satisfying intro, destroy test, absurd alternative, skeptical voice, street question.
- Vary the type, not the words. At least 4 different types per batch. Different first frames, because Meta groups ads with the same opening.
- Numbers the repo cites: Billo's H1 2026 average Meta hook rate 25.44% (beauty 28.1%, apparel 22.9%, pets 21.3%); 90% of ad recall lands in the first 6 seconds; a hook in picture and sound together gives 1.5x purchase intent; and a high hook rate with poor hold still burns money, so the hook has to lead into the product.
- Safe zone for a 9:16 text overlay: out of the top 14%, the bottom 35% and 6% at each side.

### The edit chain, FFmpeg only

Every command in `short-form-ffmpeg-cookbook` was run on test media. Probe first, one recipe at a time, check with ffprobe and a frame grab.

```bash
# 9:16 centre crop, or with a subject offset, or the whole frame over a blurred copy
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -crf 20 -c:a copy v.mp4
# burned captions (needs libass), or ASS for karaoke, or soft subs with no re-encode
ffmpeg -i v.mp4 -vf "subtitles=s.srt:force_style='FontName=Arial,FontSize=14,Bold=1,Outline=2,Alignment=2,MarginV=60'" -c:v libx264 -crf 20 -c:a copy c.mp4
# music ducked under the voice
ffmpeg -i in.mp4 -i m.mp3 -filter_complex "[0:a]asplit=2[voice][key];[1:a]volume=0.4[m];[m][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[d];[voice][d]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac out.mp4
# loudness check, platforms normalise near -14 LUFS
ffmpeg -i out.mp4 -af ebur128 -f null -
```

- Keep captions out of the bottom 14% and the right edge, where the platform buttons sit.
- Every clip in a concat filter needs an audio track; give a silent one with `-f lavfi -i anullsrc=r=48000:cl=stereo -shortest`.
- `normalize=0` needs FFmpeg 4.4 or newer.

### Presets that exist in the repo, ready to reuse

`caption-styles` 17 looks, `title-design` 9 templates, `transition-craft` 6 transitions with the core length in frames and where the peak lands, `social-overlays` 11 conversion overlays per platform, `kinetic-type-art` 17 typography templates, `motion-formats` 7 complete formats with beat structures in seconds, `footage-effects` 8 effect chains, `app-ui-mockups` 10 animated UI mockups, `maps-and-data-motion` 8 map and data animations. Each one is a preset file with real numbers, not a mood.

### Judging before delivery

`media-judge` measures a finished asset and writes facts with timestamps: broken frames, banding after a simulated X or YouTube re-encode, numbers that jiggle, spelling, too much on screen, nothing leading the eye, motion with no cause. Then a human eye on what the code flagged. The rule in the repo is that a claim needs a measurement behind it; hints without a measurement are labelled as hints.

## Pitfalls

- Quoting a job as one number when the ad needs three takes per keeper. Seedance 2.5 runs about 3 attempts per usable clip, Kling 4 about 1 to 2.
- Generating video before the stills are approved. It is the most expensive mistake in the repo.
- Swapping models mid-ad. Face, light and grain drift and the cut shows it.
- Treating a hook as a caption swap. Meta reads similar openers as one creative.
- Burning in text that sits under the platform UI.
- Running a first-person result line through an AI voice for a paid ad.

## Acceptance checks

- Price quoted in dollars first, with the balance checked, before any paid call.
- Stills approved by the person before video generation.
- Product label readable in the delivered frames, letter for letter.
- Hook: three layers agree, product visible by second 2, text inside the safe zone, claim provable.
- Captions inside the safe zone, music ducked, loudness near -14 LUFS.
- AI disclosure set where the platform requires it, and generation logs kept.
- A judging pass with measurements on the final file before it is sent.
