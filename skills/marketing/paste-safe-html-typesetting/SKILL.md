---
name: paste-safe-html-typesetting
description: Turn a Markdown, Word, PDF or plain-text article into HTML that keeps its styling when pasted into an editor that strips CSS (newsletter builders, CMS rich-text fields, social publishing tools): normalise the input, pick a theme from a proven component library, parse the structure, choose components from a recipe for that article type, assemble from the library instead of inventing markup, and validate before delivery. Use when output must survive a hostile editor, when a series of articles has to look like one publication, or when a styling pipeline keeps breaking after paste.
metadata:
  version: "1.0.0"
  maturity: "L1"
  category: "marketing"
  permission_class: "R0-R2"
---

# Paste-safe HTML typesetting

Many publishing editors accept a paste and then throw away most of what made the markup work: classes, external stylesheets, sometimes whole style blocks. The output looks right in a preview and flat after paste.

The only reliable approach is inline styles on plain elements, applied per component, from a library that has already been tested in that editor. This skill is the pipeline around that library.

## Pipeline

1. **Normalise the input.** Markdown goes straight on. Word documents and PDFs are converted first and the inferred structure is confirmed before styling, because a wrong heading hierarchy is cheap to fix at this stage and expensive later.
2. **Pick a theme and say why.** One theme per publication, chosen for the subject and confirmed once. Consistency across a series matters more than the perfect theme for one article.
3. **Read the component library before writing any HTML.** The library holds the tested markup for headings, quotes, lists, tables, code, images and captions. Markup invented at the keyboard is markup that has not survived the editor.
4. **Parse the structure** into a fixed element list: title, opening, sections, subsections, emphasis, quotes, images, code, rules, lists, tables.
5. **Classify the article type** (tutorial, roundup, opinion, interview, data review, essay, case study) and take the component combination from the recipe for that type. Choosing components paragraph by paragraph is how a publication starts looking assembled rather than written.
6. **Assemble** in the theme's own order and skeleton.
7. **Validate** with a script before delivering: no classes, no external styles, no scripts, no unsupported layout properties, and every element carrying its inline styles.
8. **Deliver** the paste-ready HTML plus a local preview page.

## Rules that survive any editor

- Inline styles only. No classes, no style blocks, no scripts, no external fonts.
- Layout by table or simple block elements, never by flexbox or grid, unless the editor is known to keep them.
- Images with explicit width and a caption, because width attributes survive where CSS does not.
- Three visual levels of hierarchy at most: the reader should scan any article in the same order.
- One component per meaning. Two different components for the same job is how a publication drifts.

## The gotchas list

Keep a written list of what the editor actually did to your output: spacing collapses, list markers lost, tables reflowed, code blocks stripped of background, captions detached. That list, accumulated from real pastes, is worth more than any specification, and it is the part no documentation will give you.

## Extending the library

When a new theme is needed, generate it as a set of components with the same names and roles as the existing library, register it in the theme index, and keep the old one working. A theme that only exists in one article is a one-off, not a theme.

## Limits

Every editor is a moving target. Treat the validator as the thing to re-run after any platform change rather than trusting a library that worked last month.
