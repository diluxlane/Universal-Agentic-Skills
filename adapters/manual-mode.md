# Manual mode

For any host that can read files but has no skill loader.

1. Read `registry/skills.json` and pick by `triggers` and `summary`.
2. Open the selected `SKILL.md`. Read `references/workflow.md` only if the procedure needs detail.
3. Map the tools named in the skill to what you actually have. If a tool is missing, follow the skill's stated fallback or stop.
4. Follow the procedure. Keep the artefacts the workflow names.
5. Run the acceptance checks in `references/quality-checklist.md`.
6. Report VERIFIED, PARTIAL or BLOCKED.

Manual mode is slower but honest: nothing is assumed about the host's capabilities.
