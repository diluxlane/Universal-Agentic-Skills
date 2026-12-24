---
name: seo-audit-suite
description: Audit a site's search performance in the order that finds real problems: crawl and indexation first, then rendering and Core Web Vitals, then structure and content (intent per page, clusters, internal linking, briefs), then authority, then the specialist surfaces (local, e-commerce, hreflang and international, Bing, images), then AI-search citability, then drift monitoring. Every finding carries evidence from the live site, and anything that could not be checked is reported as skipped rather than passed. Use when auditing SEO, diagnosing an indexing or ranking problem, planning content clusters, or setting up recurring checks.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "seo"
  permission_class: "R0-R2"
---

# SEO audit suite

SEO fails in the details, and details need checklists with evidence. This skill is the order an audit actually runs in, plus the rule that keeps it honest.

## The order

1. **Crawl and indexation.** If the page is not indexed, nothing else matters. Check robots, sitemaps, canonical tags, status codes, duplicate and thin pages, and what the crawl actually reached.
2. **Rendering and speed.** A page that renders late or shifts is judged on that. Check server-rendered content, Core Web Vitals with field data where available, image weight, and layout stability.
3. **Structure.** One intent per page, a heading hierarchy that matches it, internal links that carry meaning, and clusters that link to each other rather than competing.
4. **Content.** Does the page answer the query it targets, with the specificity the query implies? E-E-A-T signals: who wrote it, why they are credible, what evidence sits on the page.
5. **Authority.** Backlinks as evidence, not as a score: who links, from what page, in what context.
6. **Specialist surfaces**, if they apply: local (profiles, addresses, service areas), e-commerce (product and category pages, feeds), international (hreflang pairs, canonical strategy), Bing, images.
7. **AI-search citability.** Clear answers in extractable form, named entities, structured data that matches the page, and the technical health underneath. An answer engine cannot cite a page it cannot parse.
8. **Drift monitoring.** A recurring check that a page which used to work still works: status, indexation, structured data, key rankings.

## The evidence rule

Every finding names its evidence: the URL, the response, the rendered output, the structured data as parsed, or the metric with its source and date. A finding without evidence is a guess, and SEO is full of confident guesses.

Report what was checked and what could not be checked. A check skipped for lack of access or data is a gap in the audit, not a pass.

## How to run it

1. Fix the scope: domain, locale, template types, date window.
2. Run the order above, recording findings with evidence as you go.
3. Rank by cause rather than by count: one indexation bug outranks twenty title-length notes.
4. Deliver a short list of causes, each with its evidence, its fix owner and the check that proves it fixed.

## Limits

- Some checks need paid data providers or account access; without them the audit is partial and says so.
- Search engines change; the order is stable, the specifics are not. Re-verify thresholds and features against current documentation.
- An audit diagnoses. It does not fix, and it does not promise rankings.
- Nothing here substitutes for knowing the business and the queries that matter to it.
