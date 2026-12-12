---
name: design-critique
description: Critique a design with a fixed order: purpose, hierarchy, system, craft, then the AI-generated tells that make work look generic. Use on any design before it ships.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R0-R1"
---

# Design Critique

Raise the quality of a design with specific, ordered criticism rather than a list of opinions.

## When to use

- A design is about to be delivered
- Work looks generic and nobody can say why

## When not to use

- A design that is already approved and shipped

## Inputs

- The design, at real size
- Its purpose and audience

## Prerequisites and tools

- Tools: `cloud_browser`
- Permission class: R0-R1
- Requires: none

## Procedure

1. State the purpose in one line; if you cannot, stop and fix that first.
2. Hierarchy: is there exactly one primary action and one entry point for the eye?
3. System: are type scale, spacing and colour drawn from a small set, or ad hoc?
4. Craft: alignment, optical spacing, line length, image crop, contrast.
5. Genericity check: centred hero with three feature cards, gradient blob, stock illustration, emoji icons, default system font at default weight, purple-blue gradient, uniform border radius everywhere.
6. Content check: does the copy say something specific, or is it placeholder-shaped?
7. Name the three changes with the highest quality return.
8. Re-look after the change, at real size, on a real screen.

## Outputs

- Ordered critique
- Top three changes
- Genericity flags

## Acceptance checks

- Critique follows the fixed order
- Changes are specific and actionable
- Real-size review, not zoomed out
- Copy was read, not just seen

## Limitations

- Critique is judgement, not measurement
- Do not enforce a house style on work that has its own system

## Sources

- Nielsen Norman Group, Visual hierarchy — https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ — hierarchy as a functional requirement
- Laws of UX — https://lawsofux.com/ — proximity and common region in grouping decisions

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
