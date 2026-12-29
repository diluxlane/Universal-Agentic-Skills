# The render contract — html-to-video

A renderer seeks the timeline. Anything that depends on real time, on a network, or on user interaction breaks that. These rules are the difference between a reproducible render and a video that looks different every time.

1. **Every timed element is a clip** with an explicit start and duration attribute. If it is visible and it changes, it has timing.
2. **One paused timeline per composition,** registered under the composition's own id. Never autoplay.
3. **Nothing visible depends on the wall clock.** No `Date.now()`, no elapsed-since-load logic, no CSS animation that runs on its own schedule.
4. **No display or visibility tweens on clips.** Toggle opacity, not existence; a hidden element that must appear is a layout change the renderer cannot interpolate.
5. **Media is never played or seeked by the page.** Video and audio are muxed at encode time, or their frames are driven explicitly.
6. **Fonts are bundled.** A web font fetched at render time is a race.
7. **Media is local.** No URL that a render machine has to reach.
8. **One composition, one file,** with the variables a person would change declared at the top.
9. **Timing is authored, not measured.** Scene durations add up to the total, and the total is stated.
10. **Transitions are explicit.** A cross-fade is two clips with overlapping timing, not a CSS transition.
11. **The page is static once loaded.** No data fetching, no scroll listeners, no hover states that affect the render.
12. **A render is verified by reading the file,** not by the exit code: duration, frame count, first and last frame, audio present.

## The work loop

| Step | What it answers |
|---|---|
| Environment check | Are the runtime, FFmpeg and FFprobe present and the right versions |
| Timeline and history check | Does the project's own state match what was authored |
| Lint | Does the project break any rule of the contract |
| Verify | Does every referenced asset and font resolve |
| Snapshot | What does this frame actually look like |
| Preview | Does the sequence read at speed |
| Render | Produce the file |
| Inspect | Is the file what was asked for |

Fix what a check reports before rendering. A render that succeeds on a broken contract produces a file that cannot be reproduced.

## Verification commands

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,width,height,r_frame_rate -of json out.mp4
ffmpeg -v error -i out.mp4 -vf "select=eq(n\,0)" -frames:v 1 first.png
ffmpeg -v error -sseof -0.1 -i out.mp4 -frames:v 1 last.png
ffmpeg -v error -i out.mp4 -af volumedetect -f null - 2>&1 | tail -5
```
