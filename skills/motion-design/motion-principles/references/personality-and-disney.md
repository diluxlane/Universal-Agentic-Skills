# Motion personality and the Disney principles, adapted for UI

Folded in from LottieFiles/motion-design-skill (MIT, read 2026-12-24). This file covers the layer above curves: what the motion says about the brand, and which classic animation principle is doing the work.

## Four personalities

| Personality | Duration | Easing | Overshoot | Paths | Squash-stretch |
|---|---|---|---|---|---|
| Playful | 150-300 ms | ease-out-back, bouncy springs | 10-20% | arcs, never straight | yes, on impact |
| Premium | 350-600 ms | cubic-bezier(0.4, 0, 0.2, 1) | 0% | smooth curves, subtle parallax | never |
| Corporate | 200-400 ms | standard ease-in-out | 0-5% | straight and short | no |
| Energetic | 100-250 ms | sharp ease-out | 0-10% | snappy, directional | rare |

Signature moves carry the identity more than the numbers do: a bounce settle, a 98 to 100% scale, a generous pause, a single accent that snaps.

## Duration by element, and by distance

| Element | Duration |
|---|---|
| Tooltip, micro-feedback | 80-120 ms |
| Button, toggle | 120-180 ms |
| Icon transition | 150-250 ms |
| Card enter/exit | 200-350 ms |
| Modal, dialog | 300-400 ms |
| Page transition | 400-600 ms |
| Dramatic reveal | 600-1200 ms |
| Ambient | 2-20 s |

Distance scaling: 50 px 0.8x, 100 px 1.0x, 200 px 1.3x, 300 px 1.5x, full screen 1.8-2.0x. Exit is 65-75% of entrance. Feedback latency: hover under 100 ms, press under 150 ms, drag start under 50 ms.

## The twelve principles, as UI translations

| Principle | In an interface |
|---|---|
| Squash and stretch | A press compresses, a release settles; keep it subtle or it reads as a toy |
| Anticipation | A small counter-move before a large one, so the eye is ready |
| Staging | One thing moving at a time that matters; the rest holds still |
| Straight ahead vs pose to pose | Pose to pose for UI: define the start, the end and the turn |
| Follow through and overlapping action | Secondary elements lag slightly behind the lead |
| Slow in and slow out | Ease both ends of a move between resting states |
| Arcs | Menus and cards travel on a curve when the origin is off-axis |
| Secondary action | A shadow, a highlight or a counter-move that supports the lead |
| Timing | Duration by weight, not by habit |
| Exaggeration | Overshoot only where the gesture carried momentum |
| Solid drawing | The resting state must look correct, or the motion is dressing a bad frame |
| Appeal | The motion should feel like the brand, not like the library default |

## Emotion to motion

| Target feeling | Motion signature |
|---|---|
| Calm | Long durations, no overshoot, opacity and small translations |
| Confidence | Short entrances, decisive easing, no bounce |
| Delight | One playful overshoot, used once per screen |
| Urgency | Fast exits, sharp curves, minimal distance |
| Luxury | Slow fades, generous pauses, one property at a time |

## Choreography

Cast before timing: lead (moves first, travels most), support (shorter, smaller follow), ambient (barely moves, never competes). Keep the stagger under a third of the sequence so the group reads as one gesture, and let the rest of the screen hold still.
