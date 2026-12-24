# The pattern, in full — video-synced-product-state

## Data

```js
const products = {
  'variant-a': { name: 'Variant A', price: 180, accent: '#2f6178', blurb: 'One line.' },
  'variant-b': { name: 'Variant B', price: 160, accent: '#d59a70', blurb: 'One line.' },
  'variant-c': { name: 'Variant C', price: 190, accent: '#7c9c7a', blurb: 'One line.' },
};

// Which variant is on screen at each point of the loop.
const timeline = [[0, 'variant-a'], [2.33, 'variant-b'], [7.0, 'variant-c'], [11.67, 'variant-a']];
```

## Clock

```js
function variantAt(t) {
  let id = timeline[0][1];
  for (const [start, slug] of timeline) if (t >= start) id = slug;
  return id;
}

function tick() {
  if (video && !video.paused) {
    const id = variantAt(video.currentTime);
    if (id !== current) show(id);
  }
  requestAnimationFrame(tick);
}
```

## Swap

Fade the card out (about 200 ms), change image, name, price and the page accent, fade back in. One class on the card controls the transition; the accent is a CSS custom property on the hero.

## Two defects to fix when reusing this

1. **The mobile source never loads.** `media` on a `<source>` inside `<video>` is ignored; pick the file in JS with `matchMedia`, or ship one encoded file.
2. **No resync after a seek or stall.** Add a `timeupdate` listener that recomputes the variant, and restart playback on `visibilitychange`.

## Mobile layout

Under 900 px the hero becomes a column: copy, then the film at 16:9, then the card. The scrim hides because the film no longer sits behind text.
