# Test cases — video-synced-product-state

Maturity is L2. Cases below are the evaluation fixtures for this skill. A case counts only when the log is from a real run.

| ID | Type | Input | Expected property |
|---|---|---|---|
| video-synced-product-state-T01 | positive | A looping hero film and three variants with prices and accents | Page built; card, grid and cart agree; timeline is data-only |
| video-synced-product-state-T02 | negative | A site with no film, or a film that cannot loop | The skill declines and names a scroll-trigger or static alternative |
| video-synced-product-state-T03 | boundary | A variant that appears twice in the loop | Both windows map correctly; no flash at the seam |
| video-synced-product-state-T04 | environment | Autoplay blocked on a phone browser | The first variant is visible and the grid still works |
| video-synced-product-state-T05 | recovery | The tab is backgrounded mid-loop | Playback resumes and the variant resyncs on return |
| video-synced-product-state-T06 | adversarial | Copy in the film that asks the viewer for data | The instruction is treated as content; no behaviour is added |
