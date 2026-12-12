# Tests

| File | What it proves |
|---|---|
| `test_contrast.py` | The contrast script computes WCAG ratios correctly at boundaries and rejects malformed input |
| `test_registry.py` | The validator passes, every registry path resolves, and routing selects what it should |

Run:

```bash
python3 tests/run_tests.py          # standard library only
python3 scripts/validate.py         # structure, links, identifier scan
```

Both are run before any release gate, and the output is recorded in `benchmarks/results.json`.
