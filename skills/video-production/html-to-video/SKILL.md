---
name: html-to-video
description: Make video from HTML by seeking a paused timeline frame by frame, so the render is deterministic and the same project stays editable afterwards - the render contract, the project shape, the work loop from doctor to render, and where media and fonts come from at render time.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R1"
---

# HTML to video

Build a video as a web page whose animation timeline is paused and seekable, then render it frame by frame. Deterministic, re-renderable, and editable by someone who does not read code.

## When to use

- A launch film, explainer, title card, chart animation, caption overlay or vertical clip built from code rather than footage.
- When the same video will be re-rendered many times with different words, numbers or colours.
- When a person who does not code must be able to tweak the result afterwards.
- When a render has to be identical across machines and runs.

## When not to use

- Editing footage you already have; that is an editor's job, not a renderer's.
- A one-off effect where a screen recording is faster.
- Anything where a real-time, interactive animation is the deliverable rather than a file.

## Inputs

- The script or storyboard: what happens, in order, with timings.
- Media: images, footage, audio, voice. All local files, never fetched at render time.
- The output format: size, frame rate, duration, and whether it needs transparency.
- The brand system, if the video must match one.

## Prerequisites and tools

- Node 22.19 or later; FFmpeg and FFprobe for rendering.
- A renderer that seeks a paused timeline. Any implementation works; a catalogue of candidates is in `tools/catalog.md`.
- Permission class R0-R1: local building and rendering. Publishing or uploading is a separate step.

## Procedure

1. **Write the contract down before the first scene.** Every timed element is a clip with an explicit start and duration; each composition registers exactly one paused timeline; nothing visible depends on wall-clock time; no display or visibility tween on a clip; media is never played or seeked; fonts are bundled.
2. **Lay out the project.** A root document that declares variables and mounts scenes, one file per composition, an assets folder for media and fonts. Names match the composition ids.
3. **Build one scene at a time and render it.** A single scene that renders correctly is the unit of progress; a whole film that fails to render is not.
4. **Run the loop.** Check the environment, check the timeline and history, lint, verify, snapshot, preview, then render. Fix what the checks report before rendering.
5. **Get media and voice in early.** Audio and images are local files copied into the project; a network fetch during render is the classic non-deterministic failure.
6. **Render, then inspect the output.** Read the file back: duration, frame count, first and last frame, audio levels. A render that exits zero is not proof.
7. **Hand over something editable.** Keep the variables that a person would change exposed at the top of each file, and say in one line which file to edit.

## Outputs

- A project folder that renders reproducibly.
- The rendered file, with its duration, size and frame rate verified.
- A one-page note: which variables to change, how to re-render, what is fixed.

## Acceptance checks

- Two consecutive renders of the same project are identical.
- Every visible element's timing comes from a clip attribute, not from a timer.
- No media is fetched from the network during a render.
- Fonts resolve locally.
- The rendered file was opened and inspected, not only produced.
- The editable variables are named and documented.

## Limitations

- Deterministic rendering does not make the video good; pacing and taste are separate.
- Heavy footage and long durations are I/O-bound; expect render time to scale with both.
- Browser-specific CSS can still differ across versions; pin the runtime.
- Audio mixing and loudness are a separate skill.

## Sources

- HeyGen, HyperFrames — https://github.com/heygen-com/hyperframes — the render contract, project shape and work loop, restated; Apache-2.0
- GSAP documentation — https://gsap.com/docs/v3/ — paused timelines and seeking
- MDN, Web Animations and requestAnimationFrame — https://developer.mozilla.org/ — why wall-clock animation cannot be rendered deterministically
- FFmpeg documentation — https://ffmpeg.org/documentation.html — encoding parameters and frame extraction for verification

See `references/` for the contract in full, the work loop and a worked example. See `LIMITS.md` for scope and change history.
