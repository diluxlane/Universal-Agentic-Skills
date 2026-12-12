---
name: source-verification
description: Verify that a source is what it claims to be, current at the version being used, and licensed for the use intended. Use before citing, quoting, bundling or redistributing anything external.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "research"
  permission_class: "R1"
---

# Source Verification

Separate 'reachable' from 'usable', and keep licence and attribution obligations attached to the material.

## When to use

- Content will be quoted, bundled, adapted or redistributed
- A dependency's version or licence matters
- A claim rests on a single secondary source

## When not to use

- Reading a page for your own understanding with no redistribution

## Inputs

- Canonical URL, author or organisation
- Version, commit or retrieval date
- Intended use: cite, quote, adapt, bundle

## Prerequisites and tools

- Tools: `web_fetch`
- Permission class: R1
- Requires: none

## Procedure

1. Identify the canonical source and the authority behind it.
2. Pin the exact version, commit or date read.
3. Read the licence text at that revision, not a badge or a summary.
4. Check asset licences separately from code licences; media is often excluded.
5. Classify the use: original, summary, adaptation, link, bundled asset.
6. Record the obligations: attribution, notice, share-alike, source offer.
7. If terms are unknown, conflicting or incompatible: link only, or hold.
8. Write the credit line exactly as the licence requires.

## Outputs

- Provenance record per source
- Licence classification
- Required credit lines

## Acceptance checks

- Licence read at the pinned revision
- Assets checked apart from code
- Unknown terms result in link-only, not a guess
- Credit wording matches the licence

## Limitations

- A permissive repository licence does not cover bundled media
- Absence of a licence is not permission

## Sources

- SPDX License List — https://spdx.org/licenses/ — canonical identifiers for licence expressions
- Creative Commons licensing overview — https://creativecommons.org/share-your-work/cclicenses/ — what each CC variant permits

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
