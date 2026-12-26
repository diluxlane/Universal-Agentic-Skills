---
name: muse-ugc-walkthrough
description: A guided seven-step walkthrough for making a person-real UGC video with Muse, built to be run with a person rather than for them. Covers the manual and automatic routes, the project folder and progress file that survive between sessions, the master-image rule that stops faces drifting, the English-prompt rule for realism, the per-step self-check, the graduation rule that removes checkpoints once a step stops producing corrections, and the photo-to-prompt reverse method. Use when walking someone through an AI UGC video step by step, when work spans several sessions, or when a reference photo has to become a reusable prompt.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R1"
---

# Muse UGC, the guided walkthrough

Source: `Frio99/muse-ugc-skills`, MIT, Copyright (c) 2026 Frio (弗里). Chinese-first. Read in full on 2026-12-26: `skills/muse-ugc-video/SKILL.md` (155 lines between the two skills), the step files it points at under `steps/`, and `skills/photo-reverse-prompt/SKILL.md`. Two skills, three Python scripts that use only the standard library (`gen_image.py`, `gen_video.py`, `review_sheet.py`).

This is the one UGC repo written as a guided process instead of a prompt library. The useful part is not the model, it is the scaffolding: a folder, a progress file, one step at a time, and a rule that a checkpoint only exists until the person stops correcting that step.

## When to use

- Walking a person through an AI UGC video over several sessions.
- Any multi-step creative job where the person has to approve each stage and might come back days later.
- Turning one reference photo into a reusable generation prompt.

## When not to use

- A single asset with no human in the loop, where the varg method and the realism rules are enough.
- Platform rules, hooks and ad structure. Those live in the varg and marketing entries.

## The two divisions of labour

- **What is said is the person's call**: purpose, audience, message, structure, shot breakdown. The agent asks, points at references and says whether a shot is achievable. Drafting is allowed on request, from what the person gave, never inventing product facts.
- **How it looks like a real phone video is the agent's job**: reverse-engineering the character, the master image, the first frames, the video prompts, the review. The person does not have to know how.

## Two routes, chosen at step 0

| | Manual, default, no setup | Automatic, advanced |
|---|---|---|
| Images | Agent writes the prompt, person generates in Gemini with Nano Banana Pro and drops the file in the folder | Person's Gemini API key, agent runs `scripts/gen_image.py` |
| Video | Agent writes the prompt and first frame, person generates segment by segment in the Muse web UI | A deployed muse2api, agent submits `jobs/` with `scripts/gen_video.py` |
| Edit | Agent writes the edit list, person cuts in CapCut | Hypit skill cuts it |

Review is always the agent's: the person drops files in, `scripts/review_sheet.py` pulls frames and builds a comparison sheet against the master image and the product photo.

## The seven steps

0. Choose manual or automatic, create the project folder, write `progress.md`.
1. Script: purpose, audience, the points to make, the lines. Person-led. Output `brief.md` and `script.md`.
2. Reference character: reverse-engineer a prompt from a reference photo. Output `ref/reference_prompt.txt`.
3. Master image: the one face everything derives from. Output `ref/master.png`.
4. Shot breakdown: the shot list and the generation list. Person-led. Output `shots.md`.
5. First frame per shot. Output `frames/`.
6. Generate clips in Muse. Output `clips/`.
7. Cut the film. Output `final/`.

Videos with no face, such as a hand-only unboxing, skip steps 2 and 3 and use the product photo as the first frame.

## The project folder

```
<topic>_UGC/
  progress.md    which step, what was approved, which route
  brief.md  script.md  shots.md
  my-rules.md    the person's review notes, turned into checkable rules
  ref/  frames/  prompts/  jobs/  clips/  review/  final/
```

`progress.md` is a step table with the route choices at the top. Read it first when a session resumes and tell the person where they stopped.

## Review calibration, the part worth stealing

- Every step has two checks: the pitfall list shipped in its step file, and the person's own `my-rules.md`.
- At the start, stop at every step and wait. Every piece of feedback becomes one checkable rule appended to `my-rules.md`, with the step and clip it came from. "She looks too polished" becomes "the person must not look retouched, skin needs real texture and small flaws (step 3, clip 1)".
- **Graduation**: when a step produces two consecutive clips with no new rule, that step moves to self-review. The agent checks it against the list and `my-rules.md`, fixes what it can, and reports only the result and what changed.
- **Regression**: if the person rejects a self-reviewed result once, that step goes back to stopping at every checkpoint.
- Graduation state per step is recorded at the top of `my-rules.md`.

## Rules that hold across every step

- **Prompts are always written in English.** In the author's testing, Chinese prompts produce faces that are prettier and more model-like; English prompts look like an ordinary person filming themselves. Talk to the person in their own language.
- **The face comes from one master image only.** Every first frame derives from the step 3 master. Never cut a frame out of the previous clip to make the next one, and never iterate a first frame several rounds; the face drifts and ends up as a different person.
- **If the product is in frame it must match the real one.** Warped packaging, changed text, changed colour or a mirrored label all count as a defect and get redone.
- **The model can be swapped.** Nano Banana Pro tested best for images; any image model that supports reference-image editing works with the same process.
- **Say the cost before generating.** Automatic image generation bills per image; tell the person how many will be made before each batch.
- **One step per turn.** Read only that step's file, do that step, show the output, wait.

## Reverse-engineering a prompt from a photo

The second skill in the repo, and the method behind step 2.

- Read the photo in a fixed order: the person (face shape, eyes and brows, nose, lips, expression, freckles, moles, natural asymmetry), hair and makeup (roots, parting, texture, volume, how strands fall), body and clothes (fit, neckline, fabric, accessories and where they sit), pose and hands, camera (height, distance, angle, front camera or mirror selfie or handheld), framing and scene, light and colour, and flaws (flyaways, slight blur, creases, clutter).
- Pick the 5 to 10 details that make it unmistakably the same photo and give them most of the words.
- Describe only what is visible, positively. Infer camera position and light from perspective, shadow and highlight.
- Never guess camera model, exact age, identity, ethnicity, unreadable text, hidden clothing or anything out of frame.
- Keep asymmetry and real proportions. No beautifying.
- Write it as prose to a photographer: person and styling, pose, camera and framing, scene, light, texture, then a few exclusions for the things this photo is most likely to get wrong.

## Pitfalls

- Letting a checkpoint exist forever. The graduation rule is what keeps the person from answering the same questions every clip.
- Treating `my-rules.md` as a diary. Each line has to be checkable, with the step and the clip it came from.
- Deriving the next frame from the last clip. It is the fastest way to lose the face.
- Writing prompts in the person's language because the conversation is in it.

## Acceptance checks

- `progress.md` current, and the route recorded.
- Every first frame derives from the master image, checked side by side.
- Product matches the real product in every shot: text, colour, orientation, shape.
- Prompts in English, and each step's own pitfall list run before showing the result.
- New feedback turned into a rule in `my-rules.md`, and graduation state updated.
- Cost stated before any batch generation.
