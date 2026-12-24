---
name: caption-and-audio-craft
description: Captions that read on a phone with the sound off (line length, reading speed, cue timing, safe zones, plate contrast, karaoke emphasis), music that sits under a voice without pumping (bed levels, ducking ramps, loudness target), and cut rhythm by format (shot length medians, the first three seconds, cutting on motion, never mid-word). Use for any reel, talking-head cut or vertical export, and when captions are too fast or music fights the voice.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R0-R1"
---

# Captions, audio and cut rhythm

Most vertical video is watched muted, on a phone, held at arm's length, for three seconds before a thumb decides. This skill is the set of numbers that make that viewing survive.

## When to use

- A reel, short or vertical export needs captions that are actually readable.
- Music and voice compete, or the mix pumps.
- Cuts feel random, or the first three seconds lose the viewer.

## When not to use

- Long-form horizontal video where the viewer has sound on.
- Deliverables with burned-in captions from a client template.

## Inputs

- The cut, its frame rate and the delivery platform.
- A transcript with word-level timings where possible.
- The music bed and its licence.

## Prerequisites and tools

- Tools: ffmpeg, a caption file format the player or platform accepts, and a loudness meter.
- Permission class: R0-R1.
- Requires: none.

## Procedure

1. Caption for the muted viewer. One or two lines, a maximum of about 32 characters per line, and a reading speed around 17 characters per second. If a cue needs more, split it; do not shrink the type.
2. Place cues on the speech, not on the edit: start a cue a few frames before the word, end it a few frames after, and never let a cue straddle a cut.
3. Keep captions inside the platform's safe zones: clear of the bottom interface bar, the right-hand action rail and the top header. Check at 100% on a phone-sized frame, not on a desktop timeline.
4. Make the plate carry the contrast: a solid or blurred backing plate behind text, or a text stroke, and test the worst frame (a bright sky behind white type).
5. Use emphasis sparingly: colour or scale on the one or two words that carry the meaning, not on every noun.
6. Mix for the voice. Duck the music under speech with a short ramp (about 150-250 ms) rather than a hard cut, keep the bed roughly 12-18 dB below the voice, and master the mix to a platform-appropriate loudness target (commonly -14 LUFS integrated) with a true-peak ceiling.
7. Cut on motion, not on stillness; never cut mid-word; keep shot lengths within a format's rhythm (shorter in the first three seconds, longer once the viewer is held).
8. Watch it once muted, once at low volume, once at full volume, on a phone, before delivering.

## Outputs

- A caption file plus a burned-in variant when the platform requires it.
- A mix with a stated loudness target and true-peak ceiling.
- A cut with a stated rhythm rule and the first three seconds designed.

## Acceptance checks

- No caption exceeds the reading-speed limit at the delivery frame size.
- Captions avoid the platform's interface zones.
- The mix measures at the stated loudness with no clipping.
- The first three seconds state the subject without requiring sound.

## Limitations

- Platform safe zones change; verify against the current interface.
- Reading-speed figures are averages; dense technical wording needs slower cues.
- Loudness normalisation by the platform can undo a careful master.

## Sources

- vidmoat/skills — https://github.com/vidmoat/skills — Apache-2.0 scripts, CC-BY-4.0 text; caption, audio and pacing guidance read 2026-12-22.
- EBU R 128 — https://tech.ebu.ch/publications/r128 — loudness and true-peak practice.

See `references/` for the caption and mix numbers, and `LIMITS.md` for scope and change history.
