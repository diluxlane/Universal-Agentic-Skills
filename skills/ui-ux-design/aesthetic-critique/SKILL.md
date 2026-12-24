---
name: aesthetic-critique
description: A seven-step protocol for judging whether something looks good, with the vocabulary behind each step: where the eye lands in three seconds, the squint test for three-layer structure, the greyscale test that proves hierarchy is carried by value and not by hue, the negative-space test that separates meaningful void from unfilled space, the crop test for what to remove, a comparison that breaks a tie, and a change list of three to five concrete actions. Use when reviewing any screenshot, poster, page or graphic before delivery, when someone asks "does this look good", or when a design feels wrong and the reason is not obvious.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R0-R1"
---

# Aesthetic critique: the seven-step protocol

Most design feedback is taste wearing a costume. This protocol replaces it with an order of questions that finds the real problem before anyone moves a pixel, and gives the notes a shared vocabulary: "the value structure collapses in greyscale" instead of "make it cleaner".

## When to use

- A visual is about to be delivered and needs a judgement, not an opinion.
- A page is competent but feels flat and nobody can say why.
- You need feedback a client can act on in one pass.

## When not to use

- The work is not visual (copy, data, code).
- The brief itself is wrong; critique cannot fix a wrong goal.
- Someone wants a redesign, not a diagnosis.

## Inputs

- The artefact at real size, plus a greyscale copy.
- Its purpose, audience and where it will be seen.
- Two or three references the work is measured against.

## Prerequisites and tools

- Tools: an image editor for greyscale and crop, or a browser for screenshots at two widths.
- Permission class: R0-R1.
- Requires: none.

## Procedure

1. **Three-second impression.** Look for three seconds, then say in one sentence where the eye lands. If it lands on a version number, a badge or a logo instead of the message, the hierarchy is wrong.
2. **Squint test.** Blur the detail until only light and colour blocks remain. Can you still separate main, secondary and decoration, or is it one even grey? Fix by enlarging the main element or downgrading the others, never by adding contrast everywhere.
3. **Greyscale test.** Convert to black and white. If hierarchy only works in colour, hue is carrying structure that value should carry. Two colours of similar lightness collapse into one grey.
4. **Negative-space test.** For each empty area, ask what it is doing: letting the main element breathe, isolating it, or nothing. If filling it would make the message clearer, it is a gap, not design.
5. **Crop test.** Imagine 10% and then 20% off each edge. What can go without losing the message: a status stamp, a divider, half the paragraph, most of the badges. Subtraction is the step designers skip.
6. **Comparison.** Name two or three practitioners who solved this exact tension and ask what they would do. The point is not homage; it is to break a tie between two defensible directions.
7. **Change list.** Three to five actions, each naming an element and a direction. If the list is longer than five, the diagnosis is wrong; go back to step 1.

## Outputs

- An ordered critique: what the eye does, then why.
- A change list of three to five concrete actions.
- A note on whether hierarchy survives in greyscale and at 20% crop.

## Acceptance checks

- Every step was answered, in order, before any advice.
- No advice is a token swap ("use a different grey") without naming the intent.
- The change list is five items or fewer.
- The critique was made at real size, not zoomed out.

## Limitations

- A critique method, not a generator: it will not produce a design.
- It depends on the references you bring; weak references give weak comparisons.
- Deliberate rule-breaking is legitimate; the protocol flags it, it does not forbid it.
- Accessibility and engineering review are separate skills.

## Sources

- caoxg/claude-skill-aesthetic-foundations — https://github.com/caoxg/claude-skill-aesthetic-foundations — MIT; SKILL.md, critique-protocol, composition, grid-and-rhythm, typography, colour, visual-hierarchy and negative-space notes; read 2026-12-22/23.
- Gestalt grouping principles — https://www.nngroup.com/articles/gestalt-proximity/ — proximity and similarity as the basis of hierarchy.

See `references/` for the vocabulary sheet, and `LIMITS.md` for scope and change history.
