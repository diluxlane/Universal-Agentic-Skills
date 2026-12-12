# Benchmarks

What has actually been measured, with the date, the tool versions and the raw numbers. No model-versus-baseline comparison was performed, and none is claimed.

## Method

| Item | Value |
|---|---|
| Date | 2026-12-10 |
| Python | 3.11 (CI target) |
| Dependencies | standard library only |
| Machine | container, 2 vCPU |

## What was run

1. `python3 scripts/validate.py` — structure, registry, dependency graph, relative references, identifier and secret scan.
2. `python3 tests/run_tests.py` — 13 tests: 9 contrast, 4 registry and routing.

## Results

- Validator: PASS. 315 files scanned, 54 SKILL.md packages, 54 registry entries, 0 dependency cycles, 0 identifier findings.
- Tests: 13 run, 0 failures, 0 errors, 0 skipped.
- Routing baseline: recall 0.50 (13 of 26 expected selections across 10 cases), full pass 3 of 10, exclusion violations 0.

## What the routing number means

The router is a bag-of-words matcher over skill ids, summaries and triggers. It is precise (it never selected a skill whose exclusions applied) and weak on recall (it misses skills that share no vocabulary with the request). It ships as an experimental convenience, not as the routing policy. The policy is `skills/universal-master/references/routing.md`, which a model follows with judgement.

The number is recorded rather than hidden: a test asserts it does not regress below 0.45, and raising that floor requires improving the router, not editing the test.

## What was not measured

- No model-versus-no-model comparison. Running the same suite with and without skills needs a host and a budget that were not available; claiming an improvement without it would be fabrication.
- No host compatibility run (see `docs/compatibility.md`).
- No independent human review, so no level above L3 is claimed.
