# Install and use

## Read-only use (works everywhere)

1. Clone or download the repository.
2. Open `registry/skills.json`, or browse `skills/`.
3. Give the model the one `SKILL.md` it needs, plus `references/workflow.md` if the procedure is long.
4. Map the tools the skill names to what you actually have. If a tool is missing, follow the skill's fallback or stop.

This works with any host that can read files: Claude Code, Codex, Cursor, a chat window, a local model.

## Router

```bash
python3 scripts/router.py "build a landing page for a bakery with motion"
python3 scripts/router.py --json "compare three static hosts"
```

The router prints the shortlist and a mode hint. It does not run anything.

## Validation and tests

```bash
python3 scripts/validate.py
python3 tests/run_tests.py
```

No dependencies beyond Python 3.9+.

## Skill-directory CLIs

Some hosts have a skill installer (for example the `skills` CLI from vercel-labs). **This repository does not ship an install command and does not recommend a specific CLI.** If you use one, check its current documentation, install only the skills you intend to use, and verify what it wrote to disk. Any `npx`-style command in other projects' docs is their instruction, not this project's.

## Uninstall

Nothing is installed globally by this repository. To remove it, delete the directory you cloned and remove any files you copied into a host's skill folder.
