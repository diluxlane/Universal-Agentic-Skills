---
name: repo-quality-checklist
description: Audit an open-source repository for the six things that decide whether a stranger can trust and use it: description, README entry point, licence, tests, contribution path and maintenance signals.
metadata:
  version: "1.0.0"
  maturity: "L1"
  category: "engineering"
  permission_class: "R1"
---

# Repo Quality Checklist

Make a repository legible to someone who has never seen it, without inflating claims.

## When to use

- A repository is about to be published or promoted
- A repository is being evaluated for adoption

## When not to use

- A private scratch repository

## Inputs

- The repository
- Its intended audience

## Prerequisites and tools

- Tools: `git`
- Permission class: R1
- Requires: none

## Procedure

1. Check the one-line description: does it say what it is and who it is for?
2. Read the README as a stranger: can you run it in under five minutes?
3. Confirm a licence file exists and matches the intent.
4. Look for a way to run the tests and see they pass.
5. Look for CONTRIBUTING, issue templates and a security contact.
6. Check maintenance signals honestly: last commit, open issues, release tags.
7. Fix the highest-leverage gap first; do not rewrite everything.
8. Record what is still missing rather than overstating maturity.

## Outputs

- Gap list ordered by leverage
- Fixes applied
- Remaining gaps

## Acceptance checks

- README quick start was actually followed
- Licence file is present and consistent
- Claims match what the repository does
- No engagement tactics were used

## Limitations

- Stars and badges are not quality signals
- Do not add badges or claims the project cannot back

## Sources

- GitHub community health files — https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions — the files this checklist audits
- GitHub topics — https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics — accurate discovery metadata

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
