---
name: ugc-realism-six-rules
description: The six realism rules that decide whether an AI UGC clip reads as a phone recording or as a render, plus the ten-block prompt structure, the character-sheet method and the reference-image discipline that go with them. Use whenever an AI video has to look filmed by a person in a room, when a clip looks too clean, too perfect or like an ad, when a creator's face has to stay the same across clips, or when writing a prompt for Muse, Kling, Seedance, Veo or Runway. Model-agnostic: only the field names change per provider.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R1"
---

# AI UGC realism, the six rules

Source: `ESRHENG/ai-ugc-realism-skill`, MIT, Copyright (c) 2026 Keane (@esrhengwu). Read in full on 2026-12-26: `SKILL.md` (92 lines), plus the two reference files it ships, the source repo's references/prompt-template.md file (the ten-block fill-in skeleton with a worked example) and its references/character-sheet-prompt.md file. Bilingual, English and Chinese. Written for any model that takes reference images and native audio.

This is the shortest and most useful of the UGC repos. It says why AI video looks fake and what to do about it, in six rules and ten prompt blocks, and nothing else.

## When to use

- Any AI UGC clip: unboxing, product reveal, everyday moment, talking to camera.
- A clip already generated that looks like an advertisement pretending to be a phone video.
- Building a creator that has to look like the same person across several clips.
- Writing prompts for a model whose field names have to be adapted.

## When not to use

- Script, hook or platform-rule decisions. Those are separate from how a clip is made to look real.
- The edit, captions, loudness and export. Those are in the edit chain and the site media entries.
- Our own code-based motion work, which is not generated video at all.

## Why the usual prompt fails

The stock prompt is "UGC video shot on a phone, slightly shaky camera, a 25-year-old woman presents the product to camera, realistic skin". Every phrase in it is a trap. "Presents the product" forces a demo performance. "Slightly shaky" gives the model no concrete flaw to render. "Realistic skin" with no specifics returns beauty-filter skin. Realism does not come from camera buzzwords, it comes from imperfection in six places at once.

## The six rules

1. **Nobody performs for the camera.** The recording is incidental. No posing, no product presented to the lens, no influencer smile, no held eye contact. Glances at the camera are brief and accidental.
2. **The operator makes mistakes.** Name them concretely: the frame lags a beat behind the subject, the zoom overshoots and corrects, autofocus hunts when a hand crosses the lens, handheld drift and micro-shake, framing slightly too tight or off-centre. A flawless tracking shot reads as rendered.
3. **Appearance is specific and lived-in.** A worn sweater with a loose thread, smudged makeup, visible pores, hair not freshly styled, chipped polish. Ban "flawless skin", "stunning", "perfect features" from the prompt entirely.
4. **The background has a life in it.** A mug on the table, a charging cable, laundry on a chair, a half-open door, warm practical lamps mixed with window light. End the scene block with an instruction to leave the background alive.
5. **Sound belongs to the room.** Room tone, fabric rustle, packaging, a fridge hum, street noise through a window. Dialogue has pauses, breaths, half-finished sentences and slight overlap. The operator's voice is closer and louder than the subject's because the operator holds the phone. One line said once, in order. At least one reply starts on the tail of a laugh. No voiceover polish, no music unless the scene would have it.
6. **Identity is locked by a character sheet** that is passed on every run.

## The character sheet

- One 16:9 image, seamless mid-grey backdrop, four views: a tight head-and-shoulders portrait as the identity anchor, then full-length front, profile and back at one scale.
- Generate two sheets and keep the one whose age actually matches. Image models skew young.
- The outfit in the sheet is the outfit worn in the video. Changing clothes breaks consistency.
- Describe the person plainly: approximate age, ordinary features, one or two distinguishing details (a mole, uneven teeth, tired eyes). No superlatives.
- Turn off prompt enhancement and beautification. They are trained to make people prettier, which is the opposite of the job.
- Cost is negligible. Regenerate until the person looks like someone you would pass on the street.

## Reference images, one per surviving detail

- For a product reveal: the product closed or packaged, the product open or in use, and a close-up of any small detail that matters (engraving, logo, texture, clasp, label).
- Attach the character sheet as its own reference, and say in the prompt that it is identity only: same face, eyes, skin, hair and outfit, ignore the grey backdrop and the other views. Without that sentence the model reproduces the backdrop or puts the person in the scene twice.
- Name each reference and state its job: "Keep the product exactly as in @Image1".
- Small text and engraving stay imperfect at video resolution. If a detail must be legible, plan a close-up shot or a post overlay instead of trusting the model.

## The ten prompt blocks

Keep the order, swap the contents per scene.

1. Documentary opening: candid vertical phone footage of the kind someone films for their own camera roll, fly-on-the-wall immediacy. This sentence sets the tone for everything after it.
2. Specific place and time: "a small Paris apartment on a weekday evening in December", not "a cosy apartment".
3. The subject: who they are, what they were doing before the product appears, their mood, and the lived-in details.
4. The camera operator: who is filming and their relationship to the subject. The relationship drives the dialogue tone and the operator flaws.
5. Product references: what each image is for, and the order the product states appear.
6. Lived-in scene: clutter, practical light sources, background activity.
7. Camera flaws and no-performance rules, plus explicit bans on posing, presenting to lens, beauty filter and cinematic grade.
8. Room sound and two-person dialogue, short and natural, in the language the scene would use.
9. Three-beat timing with time ranges. For 15 seconds, 0-4s, 4-9s, 9-15s. Each beat pairs one physical action with one short quoted line. Lines stay unfinished ("Wait...", "You idiot..."), the reaction lands in the middle beat, and the last beat ends on a spontaneous gesture that shakes the phone.
10. Unfinished ending: they carry on as the recording stops. Explicit negatives: natural motion, ordinary exposure, no slow motion, no titles, no subtitles, no logos, no camera interface.

## Defaults that work

- Vertical 9:16, 720p, about 15 seconds, native audio on, all references attached. Higher resolution exposes rendering artifacts and costs more.
- Dialogue in the audience's language inside the quotes. The model speaks whatever language the quoted lines are in.
- When adapting a prompt to a new scene, change place, character, product and lines. Do not rewrite the camera-flaw and sound sentences.
- Budget two or three attempts. Change one block per retry so you learn which block fixed it.
- Rough cost at the time of writing: about $0.04 per second on budget API routes, about $0.10 per second on premium aggregators. Check the provider before quoting.

## Pitfalls

- Reviewing against beauty instead of the six rules. The right questions are: did anyone perform, was the camera too good, was the room too clean, did the sound feel produced.
- Letting a generated frame become the reference for the next clip. Face drift compounds; go back to the master sheet.
- Asking the structure to rescue a weak idea. It makes a good everyday moment believable, it does not invent the moment.
- Shipping a photoreal synthetic UGC ad without disclosure. Disclose in the caption and anywhere the platform requires.

## Acceptance checks

- Character sheet attached and the outfit matches the scene.
- One reference per product detail that must survive, each with its job stated.
- All six rules present as concrete details, not adjectives.
- No beauty or advertising language anywhere in the prompt.
- Dialogue short, natural, unfinished in places.
- Three beats timed, ending left unfinished.
- Aspect, duration, audio and reference fields verified against the provider actually called.
