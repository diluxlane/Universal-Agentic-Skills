---
name: frontend-design
description: Decide how an interface should look and behave before any code is written - a token plan of named colours, type roles and a layout concept, reviewed against the brief - and avoid the five looks that generated design clusters around by default.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R0-R1"
---

# Frontend design

Set the direction for an interface as a design lead would: choose from the subject, commit to a plan, review the plan before building.

## When to use

- Before designing a site, landing page, app screen, dashboard or component set.
- When a page looks generated and nobody can say why.
- When a design has to be reworked rather than patched.
- When a brief gives a subject but no visual direction.

## When not to use

- Judging a finished design: use a critique skill.
- Motion engineering, accessibility auditing or implementation review: separate skills own those.
- A brief that already pins a complete design system; then follow it, and use this only where it leaves a choice.

## Inputs

- What the subject is, who reads it, and the one job the page does.
- Real content: copy, product names, numbers, images. Placeholder text hides the moment the layout stops fitting.
- Any fixed brand constraints: palette, typeface, logo, existing components.
- Where it will be seen: device, context, and whether it must work without sound or colour.

## Prerequisites and tools

- A design tool, a code editor, or a text editor for the plan. No tool is required for the plan itself.
- Permission class R0-R1: planning and drafting; publishing or deploying is a separate step.

## Procedure

1. **Ground it in the subject.** Name the subject's world - its industry, materials, vocabulary, physical objects, the words its audience uses. Distinctive design comes from there, not from a style gallery. If the brief does not say what the subject is, decide one concrete subject and confirm it before designing.
2. **Write the token plan before any markup.** Four to six named colours in hex with a role each (ground, text, accent, and only as many more as the design needs); type roles (display, body, small) with the actual faces, weights and sizes; a layout concept as a rough wireframe in text; three to five principles in one line each that the page will be judged against.
3. **Review the plan against the brief.** Does each choice answer the subject, or is it a default? Where the brief pins something, follow it exactly. Where it leaves an axis free, do not spend that freedom on a cluster default (step 5).
4. **Build with real content, then read it as a stranger.** The hero is the first thing seen and should be the most characteristic thing in the subject's world. Numbered markers only where the content is genuinely a sequence. One orchestrated motion moment beats effects scattered through the page.
5. **Check against the clusters.** Generated design currently clusters around: warm cream with a high-contrast serif and a terracotta accent; near-black with one acid accent; broadsheet hairlines and dense columns; the SaaS card kit of identical rounded cards with one shadow; and template chrome (a tracked-out all-caps eyebrow above every heading, meta strings joined by middle dots, `WORD - fragment` labels, tinted near-black, monospace for small labels, an arrow on every link). Each is legitimate when the brief asks for it. None is a default.
6. **Write the copy as design content.** Plain language, one name for an action through the whole flow, errors that say what happened and what to do next. Bad copy makes good layout feel templated.
7. **Hand over the plan with the build.** The token plan, the wireframe, the principles and the motion decision go with the code, so the next change has something to answer to.

## Outputs

- A token plan: named colours with roles, type roles, layout concept, principles.
- A short direction note: what the design is doing and why, in the subject's terms.
- The avoided-defaults list for this brief, if any cluster was rejected.
- Copy guidance for the primary action and the error states.

## Acceptance checks

- Every colour and typeface in the build appears in the token plan.
- Each principle can be checked against the page.
- No cluster default appears unless the brief asked for it.
- The hero is identifiable as the subject's world, not a generic headline-and-stats block.
- Copy uses one name per action; errors state what happened.
- The plan exists as a file, not only in conversation.

## Limitations

- A direction is not a critique: this skill does not score a finished page.
- Taste is not measured here; the principles make the choices checkable, not objectively correct.
- Accessibility, performance and motion engineering are separate skills with their own gates.
- Without real content the plan is a hypothesis.

## Sources

- Anthropic, agent skills repository, `frontend-design` skill — https://github.com/anthropics/skills — the stance, the token-plan idea and the cluster list, restated
- Robert Bringhurst, *The Elements of Typographic Style* — type scale and spacing as the floor, not the ceiling
- Butterick's Practical Typography — https://practicaltypography.com/ — line length, spacing and the case against decoration
- Nielsen Norman Group — https://www.nngroup.com/ — scanning behaviour and plain-language guidance
- Plain English Campaign — https://www.plainenglish.co.uk/ — the copy rules for interface text

See `references/` for the plan template, a worked example and the checklist. See `LIMITS.md` for scope and change history.
