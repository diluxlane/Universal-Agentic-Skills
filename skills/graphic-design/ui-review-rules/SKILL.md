---
name: ui-review-rules
description: Review or build an interface against a ranked rule set with anti-patterns, ordered by user impact: accessibility, touch and interaction, performance, style selection, layout and responsive, typography and colour, animation, forms and feedback, navigation, charts and data. Use when reviewing a screen, page or component before it ships, when a design looks finished but feels wrong, when auditing an existing interface, or when building one and deciding which problems to fix first.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "graphic-design"
  permission_class: "R0-R2"
---

# UI review rules

Ten categories, ranked by how much they cost a user when they fail. Work down the list: a focus ring missing in category one outranks a type scale that could be tighter in category six.

The order matters more than the list. Reviews that treat every finding as equal produce a list of opinions and no decision.

## 1. Accessibility (critical)

Contrast 4.5 to 1 for body text, 3 to 1 for large text and for controls against their neighbours. Alt text on meaningful images, empty alt on decorative ones. Keyboard reachable, with a visible focus state. Every icon-only control has an accessible name. Form fields have real labels.

**Anti-patterns**: removing focus rings to look cleaner, icon-only buttons without labels, meaning carried by colour alone, placeholder used as a label.

## 2. Touch and interaction (critical)

Targets at least 44 by 44 pixels with 8px or more between them. Feedback on every action that changes state. No interaction that depends on hover. State changes take a visible moment rather than appearing instantly.

**Anti-patterns**: hover-only menus, 0ms state changes, tiny adjacent controls, no acknowledgement after a tap.

## 3. Performance (critical to perceived quality)

Modern image formats, lazy loading below the fold, space reserved so cumulative layout shift stays under 0.1, fonts that do not flash.

**Anti-patterns**: layout shifting as content arrives, blocking work on the main thread, unoptimised hero images.

## 4. Style selection (high)

One visual direction, chosen for the product and audience, held consistently. Icons are drawn, not emoji.

**Anti-patterns**: mixing flat and skeuomorphic idioms at random, emoji as interface icons, three directions in one flow.

## 5. Layout and responsive (high)

Mobile-first breakpoints, a viewport meta tag, no horizontal scroll, content that reflows instead of shrinking.

**Anti-patterns**: fixed pixel containers, disabled zoom, desktop layout squeezed onto a phone.

## 6. Typography and colour (medium)

16px base size, line height around 1.5, semantic colour tokens, a measure of 45 to 75 characters, body text never below 12px.

**Anti-patterns**: grey text on grey backgrounds, raw hex values in components, body text under 12px, lines that run the full width of a desktop screen.

## 7. Animation (medium)

Timing chosen per context, motion that carries meaning (where something came from, where it went), reduced-motion respected, transform and opacity rather than layout properties.

**Anti-patterns**: one duration for every transition, animating width or height, motion with no reduced-motion path.

## 8. Forms and feedback (medium)

Visible labels, errors beside the field they belong to, helper text where the format is not obvious, progressive disclosure instead of a wall of fields.

**Anti-patterns**: placeholder-only labels, a single error summary at the top, validation that fires on every keystroke, clearing what the user typed.

## 9. Navigation (high)

A predictable back action, at most five items in a bottom bar, deep links to every meaningful state, the current location marked.

**Anti-patterns**: overloaded navigation, back that exits the flow, no way to link to a screen.

## 10. Charts and data (low)

Legends and labels, tooltips for exact values, accessible colour choices, the axis starting where it should.

**Anti-patterns**: colour as the only encoding, truncated axes that flatter a trend, unlabelled data.

## How to run the review

1. Name the screen and the task it serves; a review without a task is a taste exercise.
2. Walk the ten categories in order and record only what fails, with the evidence (the state, the element, the value).
3. Rank the findings by category, then by how many users hit them.
4. Fix the top three and re-check; a review that produces twenty findings produces none.
5. Say what passed as well as what failed, briefly, so the reader knows the review had a floor.

## When building rather than reviewing

Use the same order as a build checklist. The categories are cheap to satisfy at the start and expensive to retrofit: focus states and target sizes cost minutes during construction and a refactor afterwards.
