---
name: photos-to-3d-reconstruction
description: Turn photos or a video of a place or object into metric 3D: point maps, depth, camera poses, a GLB, or a COLMAP scene for splatting. Use when a site needs a depth-parallax hero or an orbit model, a reel needs a point-cloud flythrough or a 2.5D camera move, drone or camera stills should become a 3D preview, or one photo needs a metric depth map; and to say plainly that it needs a GPU and where the free ones are.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "3d-cad"
  permission_class: "R0-R2"
---

# Photos to 3D reconstruction

A set of ordinary photos, or a short video, becomes geometry: per-pixel point maps, depth, camera poses, and from those a mesh or a splat scene. This skill covers what the pipeline gives you, what it costs, and the licence line that decides whether the output can ship.

## When to use

- A site needs a depth-parallax hero, an orbit model or a 2.5D camera move built from real footage.
- A reel needs a point-cloud flythrough of a place.
- One photo needs a metric depth map for a compositing effect.
- A physical product or space should become a 3D preview without a scanning app.

## When not to use

- A clean product render is needed; that is modelling, not reconstruction.
- The capture is a single low-resolution image of a moving subject.
- No GPU is available and the deadline is today.

## Inputs

- The capture: overlapping stills, a slow video, or one image for depth only.
- The scale reference if metric size matters.
- The intended output: depth map, point cloud, mesh (GLB), or COLMAP scene for splatting.

## Prerequisites and tools

- Tools: a reconstruction model, a GPU runtime, and a mesh or point-cloud viewer.
- Permission class: R0-R2.
- Requires: none.

## Procedure

1. Capture for reconstruction: overlap the frames heavily, keep exposure and focus locked, move slowly, avoid motion blur, include a scale reference when size matters.
2. Choose the output first. Depth only needs one image; poses and a point cloud need a sequence; a mesh needs enough parallax.
3. Run the model on a GPU. Plan where the GPU comes from: a hosted demo space with a small daily free quota, a free notebook with a few hours a week, or your own card. Check the current terms before committing to a batch.
4. Export what the next step actually consumes: point maps or depth for compositing, a GLB for the web, a COLMAP scene for splatting.
5. Decimate and clean. A raw reconstruction is heavy; simplify, remove floaters, and keep the texture budget in mind for the web target.
6. Check the licence for the weights you used. Code licence and weight licence can differ, and research weights are often non-commercial. Commercial output needs the commercially licensed weights.
7. Verify visually: render the same view as the source photo and compare. A reconstruction that looks right from one angle can be hollow from another.
8. Ship with a fallback: a poster image or a video for devices that cannot load the model.

## Outputs

- A point cloud, depth map, mesh or COLMAP scene, plus the camera poses.
- A note on capture quality, GPU used, and weight licence.
- A web-ready derivative (decimated GLB) where relevant.

## Acceptance checks

- The output format matches what the next step consumes.
- The weight licence is stated and matches the intended use.
- The model loads on the target device, or a fallback is shipped.
- The reconstruction was compared against the source view.

## Limitations

- Needs a GPU; free quotas are small and change without notice.
- Reflections, transparent surfaces and thin structures reconstruct badly.
- Metric scale requires a reference object in the capture.
- Research weights can forbid commercial use; check before building a product on them.

## Sources

- MapAnything, `facebookresearch/map-anything` — https://github.com/facebookresearch/map-anything — Apache-2.0 code and Apache-2.0 weights, with research weights under CC-BY-NC-4.0; read 2026-12-24.

See `references/` for the capture and licence checklist, and `LIMITS.md` for scope and change history.
