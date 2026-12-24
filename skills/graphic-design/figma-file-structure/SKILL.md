---
name: figma-file-structure
description: Structure a Figma file so it survives being edited by someone else: check what exists before creating anything, build token foundations first (spacing and radius variables, a two-layer colour system with light and dark modes, named text styles), put a bound Foundations frame on the canvas so the tokens are visible and self-updating, build section by section, use auto layout on every frame, and bind every fill, stroke, radius, padding and gap instead of typing values. Use when producing or reviewing a Figma file through an agent or a plugin, when a file looks right but cannot be edited or themed, or when setting up a design system inside Figma.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "graphic-design"
  permission_class: "R0-R2"
---

# Figma file structure

A file built by an agent usually looks correct and is structurally useless: typed padding, loose text sizes, one-off colours, no states. The rules below exist to prevent exactly that.

## Order of work

1. **Inspect before creating.** List the local variable collections and text styles, and search the file's libraries for variables, styles and components. Reuse what exists; a second spacing scale is worse than a slightly wrong first one.
2. **Foundations before screens.** Create spacing and radius variables, two colour layers (a raw palette, then semantic tokens with light and dark modes), and the named text styles.
3. **Show the tokens on the canvas.** A Foundations frame with one auto layout section per collection: a swatch per shade, bars sized to their spacing values, squares with their radius, one sample line per text style. Bind every sample to its variable so the frame updates when a token changes. This is the part most systems skip, and it is what makes the token layer visible to people who never open the variables panel.
4. **Build section by section.** Hero first, then one section at a time, checking the result before moving on. A whole page in one pass hides its own mistakes.
5. **Auto layout on every frame that has children**, with padding and gap bound to spacing variables rather than typed.
6. **Bind, do not type.** Fills, strokes, radius, padding and gap bound to variables; every text layer on a text style; screens bound to semantic tokens only, never to the raw palette.
7. **Self-check before reporting**: unresolved values, detached styles, frames without auto layout, text on a loose size.

## Token layers

- **Raw palette**: every hue with a full tonal range, named by colour and step.
- **Semantic tokens**: surface, text, border, action, feedback, each mapped to a raw value per mode. Light and dark are variable modes, never two sets of hardcoded colours.
- **Component tokens**: only where a component needs its own scope.

Naming: category, property, variant, state, in that order. A component that names a raw value has ended the token layer.

## Type and copy rules that keep files consistent

- One typeface per file unless a pair is asked for; a mono only for code, data and numbers.
- Sizes from a single scale; between steps, snap to the nearest step and take its line height rather than inventing a value.
- Named styles in folders by role (heading, title, body, button, caption), so the panel reads as a hierarchy.
- No loose size or weight on a styled layer; changing the weight on a styled layer detaches it.
- Copy: no hyphens inside text, no single word stranded on a heading's last line, headings broken at meaningful points by hand.

## What this does not cover

The visual values themselves. Which typeface, which scale ratio, which colours and radii are correct for a brand is a design decision; this skill is the structure that lets those decisions be changed later without a rebuild.

## Reviewing an existing file

Check in this order: are there variable collections and are they bound; do any frames have typed padding; do any text layers sit on a loose size; does the file have light and dark as modes or as duplicates; does a Foundations frame exist and is it bound; are component states defined. Report the failures with the node names, not as general advice.
