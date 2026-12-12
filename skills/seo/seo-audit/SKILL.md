---
name: seo-audit
description: Audit a site for the technical and content signals that decide search visibility: crawlability, titles and headings, internal links, structured data, page experience and content-intent match.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "seo"
  permission_class: "R1"
---

# Seo Audit

Find the fixable reasons a page does not rank, without promising rankings.

## When to use

- A site is being launched or reviewed
- Organic traffic is flat

## When not to use

- A page that should not be indexed

## Inputs

- The site and its target queries
- Access to the rendered pages and robots rules

## Prerequisites and tools

- Tools: `web_fetch`
- Permission class: R1
- Requires: deep-research-method

## Procedure

1. Check crawlability: robots.txt, sitemap, canonical tags, indexability.
2. Check that each page targets one intent and that the title states it.
3. Check heading structure: one H1, headings that describe sections.
4. Check internal links: are important pages reachable within three clicks?
5. Check structured data against the type the page actually is.
6. Check page experience: layout shift, interaction latency, mobile rendering.
7. Check content against the query: does it answer it better than the current results?
8. List fixes by expected effect, and say plainly that ranking is not guaranteed.

## Outputs

- Technical findings
- Content findings
- Prioritised fix list

## Acceptance checks

- Indexability checked before content
- Titles reviewed against intent
- No ranking promise made
- Fixes ordered by effect

## Limitations

- Search algorithms are not public; no one can guarantee position
- Do not recommend tactics that violate search engine guidelines

## Sources

- Google Search Central documentation — https://developers.google.com/search/docs — the primary source for crawling and indexing rules
- web.dev, Core Web Vitals — https://web.dev/articles/vitals — the measured page-experience signals

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
