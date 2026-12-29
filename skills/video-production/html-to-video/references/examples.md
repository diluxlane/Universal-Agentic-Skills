# Worked example — html-to-video

## A 12-second title sequence

**Project shape**

```
project/
  index.html            root composition, declares variables, mounts scenes
  compositions/
    intro.html          0.0 - 4.0
    product.html        4.0 - 9.0
    end.html            9.0 - 12.0
  assets/
    fonts/              bundled, subset
    media/              local images
```

**Root declares what a person may change**

```html
<html data-composition-variables='[
  {"id":"headline","type":"string","label":"Headline","default":"Ship the thing"},
  {"id":"accent","type":"color","label":"Accent","default":"#7A3B2E"}
]'>
```

**Each scene registers one paused timeline**

```js
const tl = gsap.timeline({ paused: true });
tl.fromTo("#headline", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.5, ease: "power4.out" }, 0.2);
window.__timelines["intro"] = tl;
```

**Timing adds up**

| Scene | Start | Duration |
|---|---|---|
| intro | 0.0 | 4.0 |
| product | 4.0 | 5.0 |
| end | 9.0 | 3.0 |
| total | | 12.0 |

**What went wrong the first time, and the fix**

The first render differed between runs because the intro used a CSS keyframe animation for the underline. That animation runs on its own schedule, so seeking the timeline did not seek it. The fix was to drive the underline from the same paused timeline. This is rule 3 of the contract, and it is the failure that teaches why the contract exists.

**Verification**

`ffprobe` reported 12.0 s, 1920x1080, 30 fps, and the audio stream present; the first and last frames were extracted and looked at; the loudness check showed the intended level, not silence.
