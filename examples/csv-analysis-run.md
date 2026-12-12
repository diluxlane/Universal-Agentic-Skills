# Worked example — cleaning a sales export

Synthetic scenario.

**Request.** "How much did we sell per month last quarter?"

**Skills selected.** csv-data-quality, data-intelligence, evidence-verification, clear-writing.

**What happened.**
1. Schema check: the date column contained three formats and two time zones.
2. 41 duplicate order ids found; resolved with the requester rather than silently deduplicated.
3. Currency column mixed LKR and USD in 7 rows; converted with a stated rate and date.
4. Monthly totals computed by script; cross-checked against a rough per-week estimate.
5. The report states the cleaning decisions before the number, because the number depends on them.

**Result.** A monthly table with the cleaning log attached, and a note that the currency conversion date affects one month by about 1 percent.
