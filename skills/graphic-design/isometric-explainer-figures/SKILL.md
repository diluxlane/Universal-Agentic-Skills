---
name: isometric-explainer-figures
description: Explain a technical idea by building it as a real isometric object in SVG: a test rig, a dial gauge, a pin-tumbler lock, a gantry plotter, with many small precise parts, four-tone shading, correct painter's order, a framed card with title, hint and live readout, and calm eased motion. Use for an explanatory figure, a technical illustration for docs or a landing page, an interactive explainer, or a drawing that shows how a system or algorithm works.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "graphic-design"
  permission_class: "R0-R2"
---

# Isometric explainer figures

Most diagrams are boxes, arrows and labels. They show the parts and hide the mechanism. This skill takes the other route: invent a real, well-made physical thing whose working is the concept, and draw it.

The reader understands the idea because they recognise the machine.

## The mapping

Start with the concept in one sentence, then find the object. Past mappings worth studying:

| Concept | Object |
| --- | --- |
| One shared GPU context serving many canvases | A gantry plotter: one print head visiting sixteen wells |
| A cache key that skips work when nothing changed | A pin-tumbler lock: when every pin matches, the plug turns and nothing is redrawn |
| Seven buffers with different bytes per texel | A chest of seven drawers, each as deep as its bytes |
| A separable blur against a full kernel | A bed-of-nails stamp beside two combs on rails |
| Light that depends on facing | A small photo studio with key and fill lamps around a turntable |

If the object needs a caption to be understood, it is the wrong object.

## Building it

- **One model, many parts.** Every number the figure displays comes from the same model that moves its parts. A readout that disagrees with the motion is a bug.
- **Kit first.** Generate repeated forms (lathe for round parts, tube for pipework) instead of drawing each one by hand; the kit is what keeps a dense scene consistent.
- **Painter's order is the hard part.** Sort solids by depth, reserve slots for live parts, and let moving pieces occupy their slot rather than re-sorting the whole scene.
- **Four-tone shading** per solid: a base tone, a lit face, a shadow face and an edge. Consistent light direction across every part.
- **Small precise parts**: screws as dots, knurled knobs, tick rulers, coil springs. Density reads as craft when it is consistent and as noise when it is not.
- **The framed card** carries the title, a one-line hint and the live readout. That frame is what turns a drawing into an explainer.
- **Calm eased motion.** The drawing carries the idea; animation clarifies a mechanism, it does not perform.

## Verification

Dense geometry has to be proved, not eyeballed. Check that nothing passes through anything, that every pipe end sits on a real mount, that no bend pinches or folds, that curved profiles keep a consistent slope, and that every overlap is drawn in depth order. When the figure has moving parts, replay the motion and check the same rules in every frame.

## Output

A standalone page that works without a framework, or a React component; optional WebGL effects rendered between the back and front layers and registered to the same isometric planes; an A4 print for a poster or handout.

## Limits

- It explains mechanism, not data. A chart is a different tool.
- Dense figures take real effort; the reference quality is hundreds to thousands of lines.
- Without a renderer you cannot check the result, and the skill should say so rather than claim a check it did not run.
