---
name: release-readiness
description: Run a release gate over a candidate: scope, evidence, privacy, licence, tests, rollback and the exact artefact identifier. Use before anything becomes visible to other people.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "engineering"
  permission_class: "R3-R4"
---

# Release Readiness

Prevent an unreviewed artefact from becoming someone else's problem.

## When to use

- A candidate is about to be published, deployed, shared or tagged
- A visibility or audience change is proposed

## When not to use

- A draft that only the author will see

## Inputs

- The candidate and its exact identifier (commit, file hash, version)
- The approval that covers this exact candidate
- The rollback route

## Prerequisites and tools

- Tools: `git`
- Permission class: R3-R4
- Requires: test-design, source-verification

## Procedure

1. Freeze the candidate and record its exact identifier.
2. Re-run the automated gates: schema, tests, link check, secret scan, identifier scan.
3. Do a manual pass for the things scanners miss: names, places, screenshots, sample data, comments.
4. Confirm licence and credits are complete for everything included.
5. Confirm the audience and visibility match what was approved, not what is convenient.
6. Confirm the rollback: how to withdraw, and what cannot be withdrawn.
7. Ask for approval with the identifier, the gate results and the known limitations.
8. After release, read back what the audience actually sees.

## Outputs

- Gate results per check
- Candidate identifier
- Approval request text
- Read-back evidence

## Acceptance checks

- The identifier is exact and immutable
- Approval names the same identifier
- Known limitations are listed, not omitted
- Read-back was done as an outsider would see it

## Limitations

- Publication is irreversible in practice; withdrawal does not guarantee erasure
- Approval of a previous candidate does not carry over

## Sources

- GitHub repository visibility — https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility — what a visibility change exposes
- Semantic Versioning — https://semver.org/ — what a version number promises

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
