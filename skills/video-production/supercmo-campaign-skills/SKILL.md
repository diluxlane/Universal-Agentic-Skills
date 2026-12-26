---
name: supercmo-campaign-skills
description: A twenty-three skill campaign system for AI-made ads, read to code level: product analysis, the product description that holds a product identical across shots, casting AI actors, storyboard sheets, clip prompt writing per model, UGC versus brand-ad routing, product photography, image ads, audio, campaign planning, competitor ad research, ad cloning, format adaptation and ad copy. Includes the rules that make generated video render properly: primary actions of two to three seconds, change of state never rendered, no label transcription, media labelling per model guide, and the clip-count maths from a model's minimum and maximum. Use when a product has to become a full campaign, when a generated clip breaks the product or the hands, or when prompts have to be written for a specific video model.
metadata:
  version: "1.0.0"
  maturity: "L3"
  category: "video-production"
  permission_class: "R0-R2"
---

# SuperCMO, campaign skills

Source: `SupercmoHQ/superCMO-skills`, Apache-2.0. Read on 2026-12-26: all 23 skill files at description and heading level (3,521 lines), and in full `generating-ugc-videos` (245 lines) and `writing-video-prompts` (253), plus the rules in `generating-product-photos` and `generating-image-ads`. Reference files under `references/` are per-model prompt guides; they were read at structure level.

Where the other repos give one pipeline, this one gives the campaign around it: analyse the product, analyse the brand, research competitor ads, plan the campaign, then produce stills, videos and audio that all hold the same product and the same actor.

## When to use

- A product has to become a set of assets, not one video: photos, image ads, UGC videos, ad videos, audio, adapted to several formats.
- A generated clip has broken the product, duplicated a hand, or snapped a jar shut mid-beat.
- A prompt has to be written for a named model and the layout rules differ between models.
- Cloning or adapting a competitor's ad without copying it.

## When not to use

- Deciding whether a claim is allowed. That is a compliance and platform-rules question, not a production one.
- Editing real footage. That is the FFmpeg chain.

## Settled defaults, never re-asked

- Output is 9:16 unless 16:9 was explicitly asked for.
- Clip model is `seedance-2.0-fast` with audio on unless a model is named.
- Storyboard sheets are `gpt-image-2` at 16:9.
- The clip count comes from the length, and clips are always joined with hard cuts and no transitions.

## The product description, written once and reused verbatim

Reusing it unchanged across every storyboard is what keeps the product the same object. Re-phrase it between calls and the model renders a different product.

- Material and finish, surface by surface: brushed steel barrel, matte soft-touch collar, woven strap.
- Size in real measurements and how it sits against a hand. Real numbers, not "about the size of a phone", which the model renders inconsistently.
- Two to five visual anchors verifiable in the product image: exact colours, the shape of a closure, the gauge of a strap, a distinguishing mark.
- The mechanism: the parts that move, how it opens and closes, where anything dispenses.
- What may be done with each part. Nothing later does anything to the product that is not on that list.
- **Never transcribe the label.** Spelling out the printing invites the model to redraw it, and redrawn text comes back warped. The facts may name it; the description never repeats it.

## Casting and the interview

- Ask once, bundled, with a free-text way out: the product (link or photo), the length (15, 30, 45, 60 or their own), whether a person in a supplied photo is the creator, and whether they have a photo of the delivery package. A promised photo is not a photo; wait for it.
- Run `image_analysis` on every supplied image, and take what each image is for from the brief, not from its contents. A person in a frame does not make it a casting photo.
- Who the creator is and where they stand: a brief that names them settles it; otherwise pick whoever the video is most believable coming from and put them where it would actually happen.

## Mode routing, and which mode wins

Review (holding and talking), unboxing (opening the package), try-on (worn), tutorial (numbered steps). Where two fit: a sealed package opened on camera is unboxing; a product that ends up worn is try-on even if a bag was opened; numbered steps or "how do I use this" is tutorial; nothing to open, wear or work through is review.

## What renders and what does not

- A **primary action** is one continuous motion at one object: picking up, tilting, putting on, pointing. Each needs about two seconds, three at most, so a clip's length is the number of primary actions it can carry.
- Never write: anything finer than a whole hand movement (working a clasp, a zip, a drawstring, a pump head), two motions treated as one, or a second object handled in the same breath.
- **A change of state never renders.** Where the product must be open, worn or empty, the panel arrives already in that state. The transition itself is never asked for, and once changed it holds; nothing later reseals, removes or restores.
- Clip count: read the model's shortest and longest clip, fill each clip to the maximum and let the remainder be the last one. On a 4 to 15 second model, 30 seconds is two 15s clips, 50 seconds is 15, 15, 15 and 5, and 18 seconds is 15 and 4.

## Prompt writing, per model

- Write one prompt per clip, hand them back together; clips in one video share a model, aspect ratio and look.
- The model's guide owns layout: the order of elements, how references are labelled, how speech and sound are marked, how to keep something out of frame. The section order of the prompt is ours and is the same whatever the model.
- A guide that shows how to write a sequence of shots is giving a layout for a clip that has cuts, not a reason to add cuts to one that does not. Whether a clip cuts is decided from the media: with a storyboard sheet, one cut per panel.
- Where a beat's opening frame is fixed, the hands, grip, product and props are already there. Write what happens next, not how it starts. Introducing something already in frame renders a second one: an extra hand, a duplicate arm.
- Label every piece of media once, in the order it is passed, and say what it is. Unlabelled, the model picks its own subject.
- Label the person on first mention in a beat, then use the plain noun. Repeating the label inside the same beat snaps the render back to the reference and breaks continuity.
- Point at the product by label and name, never describe it in the prompt; words about colour, finish and shape compete with the image already on the call. Drop the label during any verb that changes the product (opening, tearing, pouring, scooping, applying, drinking), because carrying it through forces the product back to its reference state mid-beat. Pick the label up again once it is shown intact.
- Never put a label inside quoted speech: quoted text is read aloud as written, so the label gets spoken.
- Read the storyboard sheet with `image_analysis` before writing, and take the camera position, framing distance and action from each panel as it actually rendered.

## The rest of the campaign

- `generating-product-photos` runs before any product photography: packshots, lifestyle, on-model, macro, flat lay, seasonal, infographic, floating, all holding the product identical.
- `generating-image-ads` turns a product photo or URL into a static ad or a set, holding the product identical across every frame and ratio.
- `analyzing-brand`, `identifying-competitors`, `researching-competitor-ads`, `planning-campaigns`, `adapting-formats`, `writing-ad-copy`, `analyzing-own-ads` make the strategy side: what the brand is, who to beat, what to run, how to cut it per placement, what to say, and what the numbers said afterwards.
- `cloning-video-ads` reproduces a competitor's structure with your own product, which is the same discipline as stealing structure and never wording.

## Pitfalls

- Re-phrasing the product description between storyboards.
- Asking for a state change inside a clip, then wondering why the jar snaps shut.
- Adding a cut to a clip that had no cuts, because a model guide showed a multi-shot example.
- Describing the product in the prompt while the product image is also attached.
- Casting from a photo that was never meant as a casting photo.

## Acceptance checks

- Product description written once, verbatim in every storyboard, with no transcribed label.
- Mode chosen by the routing rules, not by feel.
- Every clip's actions are whole-hand primary actions, two to three seconds each, and no state change is asked for.
- Clip count and durations within the model's real minimum and maximum.
- Media labelled once each, product pointed at and not described, labels dropped during destructive verbs.
- Product identical across every frame and ratio in the delivered set.
