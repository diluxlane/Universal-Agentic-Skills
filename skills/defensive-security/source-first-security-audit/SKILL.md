---
name: source-first-security-audit
description: Audit code for security with findings that carry a source path and an independent check instead of a checklist score. Three workflows (diff review of one change, unit review of a codebase in roughly twelve-file units, and a six-phase audit with a coverage ledger), one finding contract with three verdicts (confirmed, needs_validation, rejected), keep-or-drop rules that kill checklist noise, a threat-model format, and a report schema. Use for any security review of code you own or are authorized to review, a pre-merge pass on a risky change, or a "is this safe" question that needs evidence.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "defensive-security"
  permission_class: "R0-R2"
---

# Source-first security audit

A finding is a boundary failure with a source path, not a deviation from a checklist. Everything here follows from that sentence.

## When to use

- A repository you own needs a review before release, or one part of it does: auth, row-level rules, uploads, admin routes.
- A branch or pull request needs a quiet, cheap security pass before merge.
- One specific question needs an answer with evidence: "can a member read another member's record through this route".
- A project needs a threat model its owners will keep.

## When not to use

- Scanning a third-party site, or testing a live or shared deployment.
- Running payloads against systems you do not own.
- Auditing code you have no permission to review.

This skill is read-only by design: the default audit executes nothing.

## Inputs

- The repository, at a known commit, and the permission you have.
- The trust boundaries that matter: anonymous, member, admin, service; browser, server, database.
- Any deployment facts the source cannot show (proxy behaviour, bucket policy, identity-provider settings, feature flags).

## Prerequisites and tools

- Tools: a code search tool, and optionally a sandbox for reproduction.
- Permission class: R0-R2.
- Requires: none.

## Procedure

1. Choose the workflow. One change: diff review, one bounded read-only pass. One question: guidance mode, a written answer with no audit files. A codebase: unit review, one reviewer per unit of about twelve files, then a second check and a cross-unit pass. Reproduction, a coverage ledger or a formal report: six-phase audit, scoped to the parts that matter.
2. For each candidate, name all six: the lower-trust principal, the input or action it controls, the control that should stop it, the exact file and line path, the affected asset, and the concrete result. Anything missing is a hardening note, not a finding.
3. Separate three facts that checklists merge: the control is absent, the control is absent and reachable, and the attack succeeds. Only the third is a confirmed finding.
4. Write the verdict. `confirmed` needs a complete source trace plus a bounded observed result, and only then gets a severity. `needs_validation` is a real hypothesis blocked by one exact fact the source cannot show: it carries the fact and a validation plan an owner can run, and no severity. `rejected` is kept on purpose so a later run does not re-litigate it without new evidence.
5. Anchor severity to impact: critical for unauthenticated code execution, full data-store access or arbitrary account takeover; high for an explicit control fully defeated with real consequences; medium for a real violation with limited blast radius or uncommon preconditions; low for non-secret internal disclosure. Overall severity never exceeds demonstrated impact.
6. Write conditional findings where the deciding fact is outside the repository: keep them, rank them, mark them conditional, and list the fact for the owners.
7. Produce the artefacts the workflow asks for: a report, a machine-readable findings file, a coverage ledger that says what was not looked at, and a threat model if one was requested.
8. State the limits in the report: what was reviewed, what was not, and which findings depend on facts outside the code.

## Outputs

- Findings in the three-verdict contract, each with a source trace and a stable fingerprint.
- A coverage ledger naming what was reviewed and what was skipped.
- A threat model draft when requested.

## Acceptance checks

- Every confirmed finding has a source trace and an observed result.
- No needs_validation record carries a severity.
- No finding is a missing practice without a demonstrated consequence.
- The report names what was not reviewed.
- Nothing was executed against a system the reviewer does not own.

## Limitations

- Source reading cannot prove runtime behaviour; some findings stay conditional by nature.
- Large audits need many reviewers and a coverage ledger, or they quietly sample.
- A clean report is not proof of safety; it is a statement about what was read.
- Reproduction requires a sandbox and explicit authorization.

## Sources

- Cloudflare, `cloudflare/security-audit-skill` — https://github.com/cloudflare/security-audit-skill — MIT; SKILL.md, reconnaissance, hunting, validation and reporting, unit and diff review, threat model, delegation, report schema and the attack-class files; read 2026-12-22.

See `references/` for the finding contract and severity anchors, and `LIMITS.md` for scope and change history.
