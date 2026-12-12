---
name: media-rights-and-sourcing
description: Source images, footage, music and fonts you can actually use: check the licence per asset, record it, and choose a lawful fallback when the asset you want is not available.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "video-production"
  permission_class: "R1"
---

# Media Rights And Sourcing

Keep every asset in a deliverable lawful and traceable, without stalling the work.

## When to use

- A deliverable needs media that was not supplied
- A specific clip or track is wanted but its rights are unclear

## When not to use

- The person supplied all media with rights

## Inputs

- The asset needed and its role
- The intended use: commercial, editorial, personal

## Prerequisites and tools

- Tools: `web_fetch`
- Permission class: R1
- Requires: source-verification

## Procedure

1. List the assets needed with their role in the piece.
2. For each, find the rights holder's own statement of licence.
3. Record: source URL, licence, attribution required, restrictions, date checked.
4. Prefer official free libraries and public-domain sources over aggregators.
5. If the exact asset is not licensable, offer alternatives: licensed stock, a similar free asset, an original substitute, or a design that does not need it.
6. Never remove a watermark or bypass an access control to obtain an asset.
7. Attach the licence record to the deliverable.
8. Re-check the licence if the use changes from personal to commercial.

## Outputs

- Asset licence register
- Attribution lines
- Fallback options

## Acceptance checks

- Every asset has a recorded licence
- Attribution wording matches the licence
- No watermark or access-control circumvention
- Commercial use re-checked

## Limitations

- Free to view is not free to reuse
- Platform terms can forbid downloading even when the file is technically accessible

## Sources

- Creative Commons licensing overview — https://creativecommons.org/share-your-work/cclicenses/ — the licence variants and their obligations
- Wikimedia Commons, reuse guidance — https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia — attribution practice for free media

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
