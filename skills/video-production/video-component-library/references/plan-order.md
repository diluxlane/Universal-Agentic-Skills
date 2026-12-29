# Plan order and design rules — video-component-library

## Order

| # | Choose | Why in this position |
|---:|---|---|
| 1 | Beats: what each line needs | Choosing pieces before beats produces a slideshow |
| 2 | Theme (and read its notes) | The theme constrains palette, type and timing for everything after |
| 3 | Caption style | Depends on the theme and on whether a speaker is on screen |
| 4 | One animation per beat, by job | Job first prevents two competing hero moves |
| 5 | Backgrounds and cut-outs | The skeleton exists, so these fill gaps rather than set them |
| 6 | Sound and music | One sound per visible move, at a level under the voice |
| 7 | Copy the pieces in, edit configuration only | Keeps the library piece recognisable and re-updatable |
| 8 | Replace stand-ins | A generated presenter face must never ship |

## Design rules

**Per scene, four questions.** What is the one thing to look at? Can it be understood with the sound off in one second? Is something moving on the first frame? Does it differ from the scene before?

**Text.** The biggest text is the message, roughly three times the rest. Three to five words at a time; the voice carries the sentence. Two typefaces at most. A minimum readable size on a 1080-wide frame. Tight spacing for large type, normal for small. Never rely on colour alone: text over an image needs a dark area behind it and must survive greyscale.

**Layout.** One focal point with about a third of the frame empty. One alignment edge for the whole video. Picture count sets energy: one is calm, two compares, three or more is busy on purpose. Keep the bottom strip and the right side of the lower half clear of platform controls. Break the frame once, for the key scene.

**Colour.** One ground, one text colour, one accent. The accent means one thing and means it in every scene. Change the ground for variety, not the palette.

**Movement.** Fast out, soft stop: use an exponential or quart ease for arrivals. Wind up briefly in the opposite direction before a big move. Curved paths for objects, straight for type. Overshoot is a choice, never mixed within one video. Stagger arrivals slightly. Hold a finished scene long enough to read. Every move shows order, cause, size or change, or it goes.

**Cuts and sound.** Mix wide, medium and close. Cut on a word or a beat (one beat in seconds is 60 over the tempo). Hard cut by default; two or three special transitions per video. Carry a colour, position or object across the cut. One sound per visible move, quieter than instinct suggests, and leave some moves silent. A short gap in the music before the key line beats a louder effect.

**The first two seconds.** The most interesting picture first, not a logo or a greeting. What the viewer gets, in their words. Something changes before the first second and a half.
