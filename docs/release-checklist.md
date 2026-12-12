# Release checklist

Run in order. Any "no" stops the release.

1. [ ] Working tree clean; candidate frozen at an exact commit SHA.
2. [ ] `python3 scripts/validate.py` → PASS.
3. [ ] `python3 tests/run_tests.py` → all tests pass.
4. [ ] Manual read of every changed file since the last release.
5. [ ] Identifier scan reviewed by a person, not only by the script.
6. [ ] Licence file present and consistent with the intent (owner decision).
7. [ ] `CREDITS.md` and `NOTICE` complete for everything included.
8. [ ] `registry/*.json` valid, paths resolve, no dangling eval ids.
9. [ ] Compatibility table honest: no untested claim presented as tested.
10. [ ] Changelog entry written for this version.
11. [ ] Backup of the candidate taken and verified restorable.
12. [ ] Owner approval obtained for **this exact SHA** and the intended visibility.
13. [ ] After publication: read back the public page, the README links and the tag as an outsider.

## Destination

Publish only from a clean destination, never by flipping the current working repository public.
