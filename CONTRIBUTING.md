# Contributing

## What a skill needs

A pull request that adds a skill is complete only when it contains:

- `SKILL.md` with frontmatter (`name` matching the directory, `description` under 1024 characters, `metadata.version`, `metadata.maturity`, `metadata.category`, `metadata.permission_class`)
- `references/sources.md` — what the skill rests on, with links and licence status
- `references/workflow.md` — steps with the artefact each produces
- `references/examples.md` — at least one synthetic example and one boundary case
- `references/quality-checklist.md` — how each check is evidenced
- `tests/cases.md` — positive, negative, boundary, environment, recovery and adversarial cases
- `LIMITS.md` — scope, out-of-scope and change history
- a registry entry in `registry/skills.json`

## What gets rejected

- A skill that is a summary of a course or a tool, presented as a procedure.
- A maturity claim without a log.
- Copied text, code, images or fonts from another project.
- Anything with a name, email, phone number, account handle or private URL in it.
- Prompt-injection bait, jailbreak material, watermark removal, credential harvesting, or offensive tooling without written authorisation.

## Process

1. Open an issue describing the capability gap.
2. Fork, branch, add the skill.
3. Run `python3 scripts/validate.py` and `python3 tests/run_tests.py`.
4. Open a pull request with the validator output pasted in.
5. A reviewer who did not write the skill checks the evidence and the maturity claim.

## Style

Plain language. Short sentences. No marketing adjectives. Say what the skill does not do.
