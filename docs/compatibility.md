# Compatibility

Every target below is **UNTESTED**. No host was available in the build environment, and a format expectation is not a test result.

| Target | Status | What would make it verified |
|---|---|---|
| Claude Code | UNTESTED | Fresh install, discovery of one skill, activation on a real task, tool mapping checked |
| OpenAI Codex | UNTESTED | Same, with repository instructions read |
| Cursor | UNTESTED | Same, with the current supported skill path |
| GitHub Copilot | UNTESTED | Same, with the current agent instruction mechanism |
| Gemini CLI | UNTESTED | Same, or a documented adapter exercised |
| OpenClaw | UNTESTED | Same, with safe execution settings |
| Hermes Agent | UNTESTED | Same, with isolated local evaluation |
| Custom AI agents | UNTESTED | Registry reader implemented, permission interface exercised |
| Local LLM agents | UNTESTED | Text-only mode run, tool support stated |

## What is actually verified

- The Agent Skills package layout is followed: `SKILL.md` with `name` and `description`, progressive disclosure through `references/`.
- The validator passes on this tree (see `benchmarks/results.json`).
- The contrast script's tests pass.

## How to report a result

Add a row with: host, version, model if known, OS, install method, activation trigger, sample task, result, tool permission behaviour, date. PARTIAL means known limitations; UNTESTED means no run; UNSUPPORTED means verified incompatibility. Keep the table honest — an inflated matrix is worse than an empty one.
