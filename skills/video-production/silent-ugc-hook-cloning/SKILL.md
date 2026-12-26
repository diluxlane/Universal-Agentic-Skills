---
name: silent-ugc-hook-cloning
description: Clone a viral silent TikTok app-ad hook with your own AI actor and your own app demo, and scale it into an account of 10 to 20 videos around one face. Covers the two modes, the interview, the Arcads MCP call sequence, the yt-dlp and ffmpeg steps that split hook from demo, the nano-banana and gpt-image face-swap prompts, the Seedance 2.5 motion transfer prompt that carries the original performance, the text overlay and stitch, the gesture and scene libraries, and the credit model. Use when a viral app ad should be recreated with your own actor, when a TikTok account has to look like one consistent creator, or when hook text variants are needed cheaply.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R2"
---

# Silent UGC, hook cloning and one-actor accounts

Source: `jasonlee-breadcrumb/silent-ugc`, MIT, Copyright (c) 2026 Jason Lee. Read in full on 2026-12-26: `skills/silent-ugc/SKILL.md` (139 lines) and the repo README. One skill, no scripts.

The format it clones: a person reacting to something off screen, a line of text over their face, then a hard cut to a screen recording of the app. No dialogue, no voiceover. The hook is generated fresh for every variation; the app demo is one real recording reused across all of them.

## When to use

- A viral TikTok app ad has to be recreated with your own actor and your own app.
- An account has to read as one person across 10 to 20 videos.
- Hook text has to be rotated over a clip that already exists, which is the free way to scale.

## When not to use

- Ads with dialogue and a product in hand. Use the varg UGC ad method instead.
- Anywhere the platform bans AI presenters, notably TikTok Shop.

## Two modes, ask which one first

- **Clone mode**: one TikTok URL in, one video out.
- **Account mode**: one TikTok video, an actor image, the app, and a count. Every scene reuses the same face in a new room, outfit and light. Approve the full scene and hook list plus the cost before generating anything.

## Phase 1, the interview

- The app: a store link is enough. Read category, features, pricing, audience and reviews, because the hook angles come from those. Ask the goal: installs, trials or awareness.
- Two assets, search the working folder before asking: the app demo screen recording (strip its audio; if it has a hook attached, split it and keep only the demo), and the actor image (frontal, well lit, at least 700px). Say so if the face is low resolution or looks like a stock photo the person may not have rights to; a generated face avoids both problems.
- The source TikTok whose hook is being cloned.

## Phase 2, verify the tool

Call `arcads_list_products`. If it answers, keep the productId and continue. If the MCP is missing, give the connection steps for Claude Code or Claude desktop and wait. yt-dlp, ffmpeg and frame reads handle the source video, so no separate video-reading skill is needed and there is no transcript to fetch because the hooks are silent.

## Phase 3, hook texts

Propose 10 to 20 on-screen texts grouped by angle, strongest first: price against the human alternative, confession, gatekeeping, mistake callout, beginner anxiety, lazy, transformation. Under 12 words, casual lowercase, with a curiosity gap that pairs with a reaction shot. Re-texting an existing clip costs nothing, which is why text is the cheap axis.

## The pipeline, per video

1. **Download and split.** TikTok's JS challenge fails intermittently, so retry in a loop instead of stopping on the first error:

```bash
for i in 1 2 3 4 5; do yt-dlp -o "video.%(ext)s" "<URL>" && break; sleep 3; done
ffmpeg -i v.mp4 -vf "select='gt(scene,0.3)',metadata=print" -an -f null -   # find the hook/demo boundary
ffmpeg -i v.mp4 -t <cut> -an -c:v libx264 -crf 18 -preset fast hook.mp4
```

2. **Build the reference image.** Generate the actor in the scene with `arcads_generate_image_nano_banana` (model `nano-banana-2`, 9:16), actor image as reference, describing room, outfit, light and gesture. To match a source frame closely, recreate the source frame first with the text stripped, then face-swap with `arcads_generate_image_gpt` (model `gpt-image-2`). The two prompts are in the source and both insist on keeping pose, clothing, background, framing and amateur iPhone quality, and on no beautifying. Image passes are free, so iterate until the face is unmistakably ours.
3. **Motion transfer, the core step.** `arcads_generate_video_seedance_25` with `referenceImages=[actor scene]`, `referenceVideos=[the hook]`, 9:16, 480p, audio off, duration equal to the hook. Prompt: keep the face, skin tone, eyes, eyebrows, hair, room, outfit and lighting from the reference image, take everything else from the reference video, reproduce eye movement, hand position, head movement, expression, timing and the handheld camera move exactly, raw amateur TikTok front-camera look, no text on screen.
4. **Trim, text, stitch.** Trim to the hook length (two to four seconds). `arcads_add_text_overlay` with `tiktok-none` for classic white text or `tiktok-dark` for stacked bars, position matching the source, `duration: full-video`, fontSize 17 to 20; chain two calls for a stacked format; local ffmpeg `drawtext` is free and instant for rotating many texts. Stitch with `arcads_stitch_videos` as [hook with text, demo].

## Scaling an account

The format comes from one source hook; the variety comes from the scene, not the motion.

- Gesture library, one per scene: hand over mouth, finger to lips, palm-forward talking, eyes closed then open, hand near mouth held, adjusting hair while glancing away, lean-in, eye-roll into a smirk.
- Scene and light library, same face rotated: warm dim lamp bedroom at night, dark bedroom with a purple-blue LED, bright daylight bedroom in an oversized hoodie, sunny bedroom in a colourful top, outdoor cafe, kitchen counter in the morning, parked car, bathroom mirror, couch under a blanket, walking outside in winter clothes.
- Wardrobe and props vary per scene; face and hair stay identical, because that is the account's brand.
- Every scene is an extreme close-up front-camera selfie: face filling most of the frame, constant handheld drift, unpolished skin, uneven light, sensor noise, no grade. White TikTok font with a black outline, two or three lines, centred, lowercase. Two to four seconds, then a hard cut to the demo.

## Arcads media mechanics

- Arcads reads uploaded files, not local paths: `arcads_get_upload_url`, PUT the bytes with a matching Content-Type, use the returned `filePath`.
- Upload URLs are single use. Re-upload a reference for every call, even the same file.
- Copy presigned URLs exactly, including every query parameter.
- Seedance takes minutes; overlay and stitch take about a minute each and are free. Poll `arcads_get_asset` after a short wait instead of looping.

## Cost

Seedance motion transfer is about 250 credits per video. Image passes, overlay, stitch, trim and new text on an existing video are free. A 10-video account is about 2,500 credits.

## Pitfalls

- Generating before the person approves the scene list and the cost.
- Using a source actor's likeness or a stock face you have no rights to.
- Letting the face drift between scenes by regenerating from a previous clip instead of the actor reference.
- Shipping a silent UGC ad for a product whose claims it cannot support. Silent format avoids dialogue, not the claim rules.

## Acceptance checks

- Hook cut at the real boundary, not a guessed timestamp, and confirmed by eye.
- Actor face identical across every scene, checked side by side.
- Motion, timing and camera move match the source hook.
- Text under 12 words, inside the safe zone, same position as the source.
- Demo recording is your app, audio stripped, and it is the real app.
- Cost approved before generation.
