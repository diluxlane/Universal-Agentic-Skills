# Motion audit — fluid-interface-motion

Run this against a running component, not a recording.

| Category | Question | Failure signal |
|---|---|---|
| Response | Does anything happen before release? | Button reacts only on click |
| Latency | Is there a timer or debounce on the input path? | 150 ms delay before the drawer moves |
| Directness | Does the content follow the pointer 1:1 with the grab offset? | Element snaps to centre on grab |
| Interruptibility | Can a moving element be grabbed again mid-flight? | Sheet finishes closing while the finger pulls |
| Origin | Does the popover come from its trigger? | Menu fades in at the centre of the screen |
| Continuity | Does an interrupt start from the on-screen value? | Visible jump on reverse |
| Momentum | Does a flick land where it was thrown? | Snap to nearest from release point |
| Material | Is each translucent layer on something solid? | Text illegible over a stacked blur |
| Reduced motion | Is there a gentler equivalent, not nothing? | Motion setting leaves no feedback at all |
| Choreography | How many things move at once, and why? | Five elements staggered for no reason |

## Phone tells

- Hover-only affordances that have no touch equivalent.
- Tap targets under 44 px.
- Fixed bars that eat the safe area.
- Text sized in px so the user's text-size setting does nothing.
- A layout that scrolls horizontally by a few pixels.
