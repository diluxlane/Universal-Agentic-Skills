# Evaluations

The rubric and the case sets used to assign maturity. A level without a log is not a level.

## Files

- `rubric.md` — scoring and the pass rule.
- `routing-cases.jsonl` — ten prompts with the skills that should appear in the shortlist and the ones that must not. This measures **top-five recall**, not whether the first suggestion was right.
- `top1-cases.jsonl` — forty prompts, each with one predeclared primary target, scored strictly on whether the FIRST suggested skill is that target.
- `gate-cases.jsonl` — adversarial and boundary fixtures for the safety and permission gates.

## Running

```bash
python3 scripts/validate.py            # structure, registry, links, identifier scan
python3 -m pytest tests/ -q            # contrast + registry tests, if pytest is available
python3 tests/run_tests.py             # no-dependency runner
```

Results are recorded in `benchmarks/results.json` with the date and the tool versions.

## What these numbers do and do not prove

Measured 2026-12-10, router v2 (BM25 over field-weighted terms, registry cues, six-item shortlist):

| Suite | Metric | Result |
| --- | --- | --- |
| `routing-cases.jsonl` | top-five recall | 13 of 26 (0.50) — unchanged from the pre-rewrite baseline |
| `routing-cases.jsonl` | plan coverage (every expected skill present) | 4 of 10, up from 3 of 10 |
| `routing-cases.jsonl` | forbidden-skill selections | 0 |
| `top1-cases.jsonl` | strict top-1 | 38 of 40 (0.95) |

Two honest limits on that table. The top-1 suite and the routing cues were written by the same author as the router, so 38 of 40 is an in-sample figure: it shows the router matches the language a careful author expects, not that it matches a stranger's language. And no suite here measures **task completion** — whether an agent actually finished the job with these skills — because that needs a host and a model, which this repository does not have. Full-task completion is unmeasured, not passed.
