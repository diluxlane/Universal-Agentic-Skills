---
name: print-layout-as-code
description: Lay a poster, flyer, carousel or one-page brand sheet out in HTML and CSS on a 12 by 8 grid, render it to a print-ready PDF with bleed plus PNG previews and automatic layout checks, build colour in OKLCH and check contrast, dither or halftone images for print, and run a preflight for bleed, resolution at placed size, embedded fonts, ink coverage and hairlines. Use for any still graphic that must look designed rather than templated, with no desktop design application.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "graphic-design"
  permission_class: "R0-R1"
---

# Print layout as code

A browser can typeset. This skill turns that into a production pipeline: a grid you place blocks on, three type levels, a small set of compositions, and a preflight that catches what a screenshot cannot show.

## When to use

- A poster, flyer, zine, carousel, story, deck or portfolio PDF has to be produced without a design application.
- Something is going to a printer and needs bleed, correct resolution and embedded fonts.
- A still graphic is needed from the same repository as the site it belongs to.

## When not to use

- Motion work; that belongs to the motion skills.
- A one-line social image, where the overhead is not worth it.
- A design that must be edited by a non-technical person in a design tool.

## Inputs

- The format: A4/A3/A5/letter, 16:9, square 1080x1080, portrait 1080x1350, story 1080x1920, or a custom size in millimetres.
- The content: one dominant idea, a handful of lines, images.
- Whether it prints; if yes, the printer's bleed requirement.

## Prerequisites and tools

- Tools: a headless browser renderer and a small render script; Python for image work.
- Permission class: R0-R1.
- Requires: none.

## Procedure

1. Write the page as HTML with a print stylesheet. Each block is placed on a 12-column by 8-row grid inside 9 mm margins with 4 mm gutters, using first-column, span, first-row and span attributes plus an alignment.
2. Render to PDF, one PNG per page, a contact sheet and a list of automatic checks: text crossing the page edge, overlapping blocks, missing fonts, low-resolution images. Fix every failure before looking at anything else.
3. Add bleed for print (commonly 3 mm) so the PDF carries trim and bleed boxes; blocks marked as bleeding extend to the cut edge.
4. Use three type levels only: display, text, micro, plus a lead on text-heavy pages. Display at least five times the text size. Medium sizes everywhere is the loudest sign of a templated document. Break display lines by hand; never leave a single word on the last line.
5. Compose one dominant element per page, a little text, and at least 40% empty space. Use asymmetry; centre only a cover or a quote. Only display type and images may leave the page, never body text.
6. Vary the composition page to page from a small set: giant word off the bottom, image corner with a lead, statement, split, giant thin number, quote on dark, image strip, colour blocks, vertical label, full-bleed image with one word.
7. Build colour as a system: one paper, one ink, one accent, roughly 60/30/10, accent used once or twice per page; invert a page every three or four for rhythm. Define colours in OKLCH and check text contrast.
8. Prepare images for print: dither or halftone rather than relying on screen gradients; check the effective resolution at the placed size, not the file's pixel count.
9. Preflight: bleed, trim, effective resolution, embedded fonts, colour space (state RGB or convert to CMYK deliberately), total ink coverage, and hairlines below the printer's minimum.
10. Look at the contact sheet yourself before delivering: rhythm, variety, empty space, alignment.

## Outputs

- A PDF with bleed and trim boxes, plus PNG previews and a contact sheet.
- A preflight report with every check and its result.
- The source HTML and stylesheet so the piece can be re-rendered.

## Acceptance checks

- No automatic layout check fails.
- Type uses no more than three levels, with display at least five times the text size.
- No page exceeds roughly 60% ink coverage on uncoated stock without a stated reason.
- Every image is at or above the effective resolution for its placed size.
- Fonts are embedded and the colour space is stated.

## Limitations

- The renderer is a browser: complex spot colours and overprint are out of reach.
- Halftoning in software is an approximation of a printer's screen; check a proof for critical work.
- Grid discipline produces clean pages, not ideas; the concept still has to come from somewhere.

## Sources

- Remicht0/graphic-design-skills — https://github.com/Remicht0/graphic-design-skills — MIT; editorial-layout, palette, print-preflight, dither, art-direction-analyzer; read 2026-12-22/23.
- W3C, CSS Paged Media and bleed — https://www.w3.org/TR/css-page-3/ — page boxes and marks.
- OKLCH colour — https://www.w3.org/TR/css-color-4/#ok-lab — perceptual lightness and chroma.

See `references/` for the composition set and the preflight list, and `LIMITS.md` for scope and change history.
