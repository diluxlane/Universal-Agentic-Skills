---
name: edit-pacing-and-captions
description: Cut a talking-head or promo piece for pace and clarity, with captions that are actually readable and audio that is levelled before anything else.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R2"
---

# Edit Pacing And Captions

Make the edit serve attention without losing the meaning.

## When to use

- Raw footage must become a finished cut
- A cut feels slow, flat or hard to follow

## When not to use

- No footage

## Inputs

- Raw footage and audio
- Target length and platform
- The key message

## Prerequisites and tools

- Tools: `ffmpeg`
- Permission class: R2
- Requires: media-rights-and-sourcing

## Procedure

1. Transcribe first; cut the transcript, then the video.
2. Remove filler, false starts and repeated points before tuning anything else.
3. Order by the viewer's question, not by the order it was said.
4. Level audio: normalise loudness, remove peaks, check on a phone speaker.
5. Add captions: 1-2 lines, 32-42 characters per line, sync within 100ms.
6. Check the first two seconds carry the reason to keep watching.
7. Check the last frame gives a clear next step or a clean end.
8. Watch once at normal speed with sound off, then once with sound on.

## Outputs

- Cut timeline
- Caption track
- Audio levels
- Two-pass review notes

## Acceptance checks

- Cut from transcript, not from memory
- Audio checked on a small speaker
- Captions readable at phone size
- Silent viewing still makes sense

## Limitations

- Captions need a licence-clear font and correct timing
- Do not add music you cannot license

## Sources

- MDN, WebVTT — https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API — caption format and timing
- W3C, WCAG 2.2 captions — https://www.w3.org/TR/WCAG22/#captions-prerecorded — the accessibility requirement behind captions

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.

For footage that comes out of a video model rather than a camera, `ai-film-production-system` covers takes, intercutting across generations and when an upscale is worth it.
