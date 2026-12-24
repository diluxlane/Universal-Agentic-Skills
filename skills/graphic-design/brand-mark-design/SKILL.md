---
name: brand-mark-design
description: Design a logo, wordmark, monogram, symbol or app icon as a process rather than a guess: brief from brand adjectives, category and cliche research, several one-sentence concepts across mark types, construction in SVG in black first, optical correction and a craft pass, the 16px, one-colour and shelf tests, a concept checkpoint before any kit is built, then colour, lockups, exports and a one-page usage guide. Use when a brand mark, wordmark, app icon, favicon or identity refresh is wanted, when a logo has to be critiqued, or when a mark must work at 16px, in one colour, on a building.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "graphic-design"
  permission_class: "R0-R2"
---

# Brand mark design

A logo is an identifier, not an explanation: simple, distinctive, relevant, working at 16px and on a building, in one colour, for decades. Everything below follows from that sentence.

## Pick the mode

| The ask | Mode | Start with |
| --- | --- | --- |
| A new mark | Design | Phase 1 |
| Feedback on an existing mark | Critique | the scorecard section |
| Modernise or replace | Redesign | equity audit, then Design |
| Guidelines, sub-brands, patterns, motion | System | the identity section |
| Favicon, app icon, variants from an existing mark | Assets | the export step |

When the ask is vague or urgent, ask at most five questions in one message, or state your assumptions in one line and go straight to concepts.

## Phase 1: brief

Name spelled exactly, what the business does, audience, three to five brand adjectives, competitors, constraints (existing colours, equity, where the mark must work), decision maker. The adjectives are the most valuable input because they become the visual cues. Write a short brief and list the assumptions.

## Phase 2: category research

See what the category already looks like so the work can avoid it. List its cliches explicitly (fintech: blue, upward arrows, shields, globes; coffee: beans, steam, cups) and treat them as off limits unless the form is genuinely fresh. Build a word map from name, offering, adjectives and promise to nouns, metaphors and opposites, then circle the intersections.

## Phase 3: concepts

Write eight to twelve one-sentence concepts across at least two mark types. A sentence that could describe a competitor's logo is not a concept. Score on idea clarity, distinction, simplicity, relevance and small-size strength, then build only the strongest three, which must also be the most different from each other.

## Phase 4: build in SVG, black first

`viewBox="0 0 256 256"` for a symbol. Solid black on white, no colour yet. Few anchors, arcs for circular geometry, angles on exact increments (0, 15, 30, 45, 60, 90), consistent stroke widths and radii, real holes through `fill-rule="evenodd"` for negative space. No `<text>` in a finished mark: construct letterforms as paths. Save every meaningful iteration as its own file instead of overwriting.

## Phase 5: test and refine, twice

Render the files and look at the pixels; drawing in code is drawing blind. Then fix:

- **Scale**: the idea survives 16 to 24px, gaps and strokes stay open.
- **Optical corrections**: overshoot round and pointed forms by 1 to 3 percent, correct the bone effect on rounded shapes, thin horizontals slightly, centre optically a little above the geometric centre, thin the reversed version.
- **Balance**: stable, not accidentally tilted, weights consistent, a near-square footprint.
- **Readings**: mirror it, rotate it 180 degrees, view it tiny, and check for unintended shapes.
- **Distinction**: shelf test against competitors; if it feels familiar and is not yours, it belongs to someone else.
- **Craft pass**: does every modified letter still read as that letter; are junctions free of notches, slivers and lumps; does it look equally resolved beside three or four marks you admire at the same size; if the concept is simply the product drawn, push it further or drop it.

## Phase 6: the concept checkpoint

Show one image: the mark large, the lockup, true 64, 32 and 16px sizes, the name, a one-line idea per concept, and a recommendation. Greyscale first, because colour triggers taste debates before the idea has been judged. Then offer the kit and wait for an answer. Build the kit only on a yes: it is most of the work and it only makes sense for an approved direction.

## Phase 7: the kit

1. Refine the chosen direction: final geometry, optical corrections, a small-size cut, a thinned reversed version.
2. Colour: one or two colours, ownable in the category, reproducible in HEX, RGB, CMYK and a Pantone reference, accessible, with the one-colour and greyscale versions still working.
3. Type and lockups: a type study, custom letters where ownership matters, optical spacing, at most two families, and horizontal, stacked, symbol-only and wordmark-only lockups with relative sizes fixed.
4. A presentation board with mockups that belong to the industry (a cafe gets cups and bags, a developer tool gets a readme and a terminal).
5. Exports: black, white, mono, square, favicon, app icon, web icon set and manifest.
6. Compact guidelines: clear space from a logo element, minimum sizes, colour codes, approved backgrounds, misuse.

## Critique scorecard

Score idea, distinction, simplicity, relevance, small-size strength, craft and system potential, each with a sentence of evidence, then name the single change that would raise the mark most. A critique that lists everything equally is a list, not a critique.

## Rules worth holding

- Simple but not plain: reduce until the idea is clear, then make one detail ownable.
- Relevant, not literal: evoke the attitude, do not draw the product.
- Timeless over trendy: build on a concept, not an effect.
- One idea, explainable in one sentence: a light puzzle is good, a riddle is not.
- Never judge a mark in a void: it has to seed patterns, icons and motion.

## Red flags to fix before showing anything

Clip-art literalism, or a category cliche with no twist. Generic initials in an unmodified stock font. More than three colours without a conceptual reason. Gradients or shadows rescuing a weak form. Details smaller than about one forty-eighth of the mark, hairlines, gaps that close at small sizes. Near-miss angles, lumpy curves, inconsistent stroke weights. Live text, rasters, filters or masks in a final file. Anything that resembles an existing mark.
