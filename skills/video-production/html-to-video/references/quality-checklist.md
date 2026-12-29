# Quality checklist — html-to-video

- [ ] Every visible, changing element has explicit start and duration.
- [ ] Exactly one paused timeline per composition, registered by id.
- [ ] No wall-clock, timer or CSS-schedule animation in the render path.
- [ ] No display or visibility tweens on clips.
- [ ] Media and fonts are local and resolve.
- [ ] Scene durations add up to the stated total.
- [ ] The project lints and verifies clean before rendering.
- [ ] Two consecutive renders are identical.
- [ ] The output file was inspected: duration, frame count, first and last frame, audio.
- [ ] The editable variables are documented for a non-coder.
