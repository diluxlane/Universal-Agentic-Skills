# Capture and licence checklist — photos-to-3d-reconstruction

## Capture

- [ ] Overlap between frames is high; no gaps in the sweep.
- [ ] Exposure, focus and white balance locked.
- [ ] Motion blur avoided; move slowly, or use a video with stabilisation off.
- [ ] A scale reference in frame if metric size matters.
- [ ] No moving people or vehicles where geometry is needed.

## Output choice

| Need | Output |
|---|---|
| Depth-parallax hero | Depth map plus the source image |
| Orbit model on a web page | Decimated GLB with baked texture |
| Point-cloud flythrough | Point cloud with camera poses |
| Splat scene | COLMAP scene handed to a splat trainer |

## Licence

- [ ] Code licence recorded.
- [ ] Weight licence recorded, separately from the code.
- [ ] Research-only weights kept out of commercial work.
- [ ] The GPU provider's terms allow the intended use.
