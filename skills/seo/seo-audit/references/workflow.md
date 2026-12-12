# Workflow — seo-audit

Run the steps in order. The artefact column is what the next step or the final report relies on; if an artefact does not exist, the step did not happen.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Check crawlability: robots.txt, sitemap, canonical tags, indexability. | Technical findings |
| 2 | Check that each page targets one intent and that the title states it. | Content findings |
| 3 | Check heading structure: one H1, headings that describe sections. | Prioritised fix list |
| 4 | Check internal links: are important pages reachable within three clicks? | Prioritised fix list |
| 5 | Check structured data against the type the page actually is. | Prioritised fix list |
| 6 | Check page experience: layout shift, interaction latency, mobile rendering. | Prioritised fix list |
| 7 | Check content against the query: does it answer it better than the current results? | Prioritised fix list |
| 8 | List fixes by expected effect, and say plainly that ranking is not guaranteed. | Prioritised fix list |

## Stop conditions

- An input required by the contract is missing and cannot be derived.
- A permission check fails: stop the affected step, keep the rest.
- Evidence contradicts an assumption the step depends on: re-plan before continuing.
