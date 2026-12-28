---
name: ai-film-production-system
description: "Make a model-generated short film in the order that stops wasted generations: script, assets, shot list, prompt, video, edit, with video always last. Owns asset IDs and versioning (one ID per element, prompts call @ids instead of re-describing), the shot-list contract (size, angle and lens on line one, four mandatory fields, the writing model decides and the video model only executes), the five-part prompt anatomy, the three-depth slop ladder (integrity, logic, cinema) repaired bottom-up one change per run, the location and material method (motivated light, anchor object, three-quarter angle, reverse view, material swatches), character sheets by selection (3/4 portrait share, panels cut at the neck, one sheet per story state, imperfection over uncanny), and credit discipline (draft low, upscale only locked cuts, clips as takes). Use for any model-made film, trailer or scene sequence, and when a take needs diagnosing."
metadata:
  version: "1.0.0"
  maturity: "L1"
  category: "video-production"
  permission_class: "R0-R2"
---

# AI film production system

Source: Higgsfield AI Film Workshop, a 104-slide deck received 2026-12-27, read page by page 2026-12-28. Vendor material, so only the method is kept: the sales pitch, product and model names, credit prices, UI steps, promotional code, bonuses and course offers are deliberately left out. Everything below is our own wording of the method; no slide text or image is reproduced.

## When to use this

- A short film, trailer, narrative scene or multi-shot sequence has to be generated rather than animated by code.
- The same character, room or prop has to stay recognisable across many shots.
- A take looks wrong and nobody can say at which depth it is wrong.
- A generation budget is being spent on clips that should have been images first.

## When not to use

- Films built from code, where every frame is a function of time: use `directed-short-film`.
- Product promos built from a fixed template: `edit-pacing-and-captions` and the production-system skills cover the edit side.
- UGC ads, talking heads and caption work: the other video-production skills.
- When the problem is only getting a browser through a model's web UI: that is automation, not this method.

## The order, and why video comes last

Six steps, in this order: **script** (scene beats, action, dialogue) → **assets** (characters, locations, props) → **shot list** (sizes, angles, timing) → **prompt** (one long structured brief per shot) → **generate** (variations) → **edit** (cut, sound, colour, upscale).

Two rules hold the order together:

1. **Video is always last.** A prompt-only route makes the model invent the face, the wardrobe, the room and the prop on every clip, so identity and geography drift and every fix costs a clip. Building the assets first turns those into fixed inputs.
2. **Decide it as an image before it costs a video clip.** Image passes are cheap and repeatable; a video pass is neither. If the frame is wrong as a still, it will be wrong in motion, only more expensive.

No approved assets, no generation.

**First scene formula** when starting from nothing: one wide, one medium and one close-up; the same face in all three; one room, so the three shots cut together.

## 1. Asset IDs and versioning

One ID per element, saved once, called by name.

- Naming pattern: `@type_role_state_version`. A character's clean baseline is `@char_leo_v1`; a costume or prop state is its own ID, `@char_leo_flamethrower_v2`. A location carries its set and direction, `@loc_bar_back_v1`; a prop is `@prop_jukebox_v1`.
- The clean baseline comes first and is never overwritten. A state change (new outfit, injury, gear, damage) is a new version, so any shot can be regenerated in any state later.
- Every element that appears in two or more shots gets an ID. One-shot background clutter does not need one.
- **Prompts reference IDs, never re-describe.** `@nisa` plus `@bar` plus `@jukebox` keeps the same face and room; "a woman with red hair in a bar" does not.
- Keep a master map of asset to scene and shot. It is the board you look at before generating, and the thing that shows which asset is missing.
- A prop whose mechanism matters (it opens, glows, fires, unfolds) gets a short reference clip of how it works, because a still does not explain function and the model will reinvent it each shot.

## 2. The shot list contract

Every shot starts with its specification on line one: **size, angle, lens**. Then four fields, and if any field is empty the shot is not ready to generate.

| Field | Example |
| --- | --- |
| Size and angle | Wide, from the doorway |
| What happens | She comes in and stops when she sees the open safe |
| Line | "No. No, no." (or: no line) |
| Seconds | 8 |

- **Sizes** (four): extreme wide, wide, medium, close-up. Choose the size for what the shot has to carry, not for variety.
- **Angles and lenses**: low, high, three-quarter, long lens, over-the-shoulder. An angle is a decision about power and geography; a lens is a decision about compression and background. Write both.
- **The split of decisions.** The writing model decides the beats, the structure, who is where, what happens, the timing, the dialogue, the camera and the light in words. The video model only executes one shot from that description. Never ask the video model to invent story, blocking or continuity; it will, and the film will not cut together.
- **What to hand the writing model**, four facts and no more: model and clip length ("one shot, 10 seconds"), who and where (`@nisa at the @jukebox in the @bar`), what happens ("she slides a record in"), the line and its delivery ("quiet, unhurried").
- **Write to the current clip limit.** Check what the model actually accepts, and split longer scenes cleanly in the edit rather than forcing them into one generation. These limits move between models, so re-check them when the model changes.

## 3. The prompt anatomy

One long structured prompt per shot, thousands of characters, in five parts:

1. **References**: the IDs in play, with what each supplies (`@nisa` face, costume, voice; `@bar`; `@jukebox`).
2. **Start state**: the exact starting position at 0:00.
3. **Timed action**: what happens, with timecodes (`0:00-0:01.5 turns the record, reads the label, inserts it`).
4. **Timed dialogue**: when the line lands and how it is delivered (`0:01.5-0:07, quiet, unhurried`).
5. **Camera and end state**: lens and move (`50mm medium close-up, slow drift in`), the light, and the final frame.

Two habits that keep prompts working:

- **Direct context, not facial muscles.** "Left lip twitches, brows furrow" produces stiff caricature; "she listens, then decides" produces a performance.
- **Change one thing per run.** When a shot is nearly right, edit that part of that prompt only. Rewriting the whole prompt to fix one gesture loses the parts that worked.

## 4. The three-depth slop ladder

Slop is whatever gives the generation away. It has depth, and it is repaired from the bottom up.

| Depth | What is broken | Looks like |
| --- | --- | --- |
| 1. Integrity | The image is not physically real | Morphing bodies, hands or props mid-motion; weightless movement or impossible gravity; objects changing size across frames; hands clipping through cups and tables |
| 2. Logic | The world stops making sense | A punch lands with no reaction; a wound gone by the next cut; rim light with no source; a character exits left and re-enters backwards |
| 3. Cinema | It is intact and still not believable | Dead blocking, actors flat and centre-frame; a generic stock composition; emotions played on the nose |

Rules of use:

- **Bottom-up only.** Without level 1, directing does not matter. Fix integrity before logic, logic before cinema.
- **Four-step take debug**: name what broke, ask why, change the input (asset, shot specification, or prompt), then run **one change** and look again.
- The tell list is worth keeping in front of you while reviewing: mush in fine detail, everything in focus, a plastic game-render look, waxy skin with no catchlight, oversharpening and halos, flat light from nowhere, blinking on repeat, a listener frozen like a statue, the wrong mouth speaking, tears on demand, sighs nobody wrote.
- **Never freeze the rules.** Re-test every habit when a new model drops; voice references, log profiles and what a model does well all change, and yesterday's workaround becomes today's artefact.

## 5. Locations and material method

Slop in, slop out: the model does not fix a bad input, it spreads it into every frame. A large share of generation quality is decided by the location.

Three checks on every location:

1. **Motivated light.** Name the source in the prompt ("one hard shaft of late-afternoon sun through the window"), and make sure the shadows stay readable. An unmotivated bright corner ruins motion.
2. **One anchor object.** A couch, a bar counter, a truck, a stage. Then block verbally against it ("Leo stands to the right of the couch"). Without an anchor, characters drift in empty space and the viewer cannot read the room.
3. **Three-quarter angle.** A dead-on flat view has no depth, and the moment the camera pans the model hallucinates side walls. Build the room in three-quarter view.

Then test it before filming:

- **Reverse view**: build the 180-degree back view, so shot-reverse-shot has somewhere to cut to.
- **Video test**: run quick shots from several angles. Props and furniture must stay anchored, and colour temperature and shadows must match between angles.
- **Character validation**: one close-up plus one wider walking shot. Ignore the acting (you are not judging direction yet); check that face, room and light hold together.
- **One-line scene brief**: the angle, one light source, one anchor. That single line is the location's contract.

**Material swatches**, for surfaces that keep coming out plastic:

1. Build the set geometry and framing with no colour and no texture (grey clay).
2. Generate real texture swatches separately: sand, rusted metal, paint, cables.
3. Recombine: feed the grey layout plus the swatches as references.

The reason: models strong at spatial layout produce plastic or oversharpened surfaces when asked to invent material, and models strong at material do not hold layout. Split the two jobs.

## 6. Character sheets by selection

Casting is selection, not one prompt.

- **Audition, then pick.** Generate dozens of faces and choose. Do not try to describe one perfect face into existence.
- **Close-up only, neutral grey background**, and specify only what the script strictly requires. Over-describing fights the model.
- **Cast face and wardrobe separately**, then combine them on the sheet.
- **Always at maximum resolution** (4K), because the video model can only take the detail that is there.

The sheet itself is a character sheet, not a portfolio:

- Dark neutral grey background.
- The 3/4 portrait is about 25 to 30 percent of the sheet.
- Full-body panels are **cut at the neck**. On a full-body panel the head is small and low-resolution; on wide shots the model grabs that blurry face and identity drifts across cuts. Cutting at the neck leaves one 4K face to reference, so identity holds from extreme wide to tight close-up.
- A catchlight and a readable iris colour.
- An asymmetric face, real skin.
- No coloured rim light, no 3D-render look.
- **Fewer panels.** Three panels beat fifteen; a sheet of fifteen faces makes the model guess which one to follow.

Then:

- **One sheet per story state.** A new outfit, a scar, damaged gear: a new sheet built from the original face, not an edit of the old sheet.
- **Imperfection beats the uncanny valley.** Symmetry reads as wrong; natural asymmetry, real pores and subtle blemishes read as a person. Sculpt the shadows, never flat beauty lighting. Keep the baseline clean (nothing torn or dirty at the start) so later states can change visibly.
- **Voice is casting too.** When voice or behaviour matters, add a short grey-background clip as the video ID, and lock the voice deliberately instead of accepting whatever each generation gives.

## 7. Credit discipline

- **Image before video** for every decision, including wardrobe, material and blocking.
- **One pass, always from the original.** Never stack edits: five tweaks in a row ruin skin and pores, and undo does not restore lost detail. Apply a single pass from the untouched master, masked to the area being changed. Not happy? Go back to the original and re-edit.
- **Draft low, upscale only locked cuts.** Nothing gets an upscale until it is locked in the edit.
- **Clips are takes.** You rarely use a whole generation. Intercut across takes: shot 1 take A can cut to shot 3 take B, because the assets are locked. Drop takes into the timeline as you generate, so missing beats show up early. One documented sequence of seven shots was built from two generations.
- **Re-blocking is free, retrying is not.** Fix choreography in 3D previs (grey boxes, animated blocking and camera path, fed in as a video reference) rather than burning generations. A phone can drive the previs camera for handheld energy no text prompt reproduces.
- **Storyboards go to the writing model**, not to the video model. Start frames are legacy: locking frame 1 restricts the camera, and clean assets plus reference-to-video give dynamic staging with locked identity.

## 8. Checklists

**Assets and locations**

- Every element in two or more shots is saved, tagged and versioned.
- The image stack is used properly: the writing model writes, the image model creates, the editor model fixes.
- Every image fix is a single pass from the original.
- Location checks done: motivated light, anchor object, three-quarter angle, reverse view, video test.
- Material swatches: grey layout plus real textures recombined.

**Characters and shot lists**

- Casting by selection, wardrobe cast separately.
- 4K sheet: neutral grey, three panels, full body cut at the neck.
- A new sheet for every story state.
- A short grey-background video ID where voice and behaviour matter.
- Every shot has all four fields, with size, angle and lens on line one.

**Control and finishing**

- Beyond text: previs, a top-down map, a prop ID or a two-second context shot where the shot needs explaining.
- Slop repair in order: integrity, logic, cinema, one change per run.
- Budget: draft low, upscale only locked cuts.
- Edit live: intercut the best takes as you go.
- Post: sound effects, music, one LUT across the film, and a re-test of the rules on the current model.

## Limits

- Model names, prices and clip limits are left out on purpose. They age in months; the method does not.
- The source's examples are one studio's film. The method transfers; its look does not, and copying it makes every film look the same.
- Generation is not deterministic. The ladder finds what can be named; a take that passes every check still needs a human eye on it.
- This is a production method, not a story method. If the script is weak, a clean pipeline delivers a weak film efficiently.

## Related skills

- `directed-short-film`: films built from code, where direction is data rather than prompts.
- `edit-pacing-and-captions`: cut rhythm, captions and audio once the takes exist.
- `ugc-script-and-montage`: the short-form, script-first route for ads rather than narrative.
- `evidence-verification`: the habit behind the ladder, checking the artefact rather than trusting the run.
