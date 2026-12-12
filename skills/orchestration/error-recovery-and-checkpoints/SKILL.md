---
name: error-recovery-and-checkpoints
description: Recover from failures with bounded retries, checkpoints and read-back verification, and keep a state record so work resumes instead of restarting. Use after any tool error, timeout or ambiguous write.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "orchestration"
  permission_class: "R0-R2"
---

# Error Recovery And Checkpoints

Convert failures into a known state with a next action, instead of repeated blind retries or silent loss of work.

## When to use

- A tool call fails, times out or returns an ambiguous result
- A write may or may not have landed
- A run is long enough that an interruption would lose work

## When not to use

- A read that failed cleanly and can simply be re-run once

## Inputs

- The error text
- What the action was meant to change
- What is already known to be true

## Prerequisites and tools

- Tools: `any`
- Permission class: R0-R2
- Requires: none

## Procedure

1. Classify the failure: transient, permission, invalid input, ambiguous write, or host outage.
2. For an ambiguous write, read the target state before doing anything else; do not re-issue blind.
3. Transient: retry at most twice, with a different approach on the second attempt.
4. Permission: stop that action, keep the rest of the run, and report the exact denial.
5. Invalid input: fix the input, never the check.
6. Checkpoint: write down what is done, what is in flight and what remains.
7. On resume, verify in-flight items first, then continue from the checkpoint.
8. Record the root cause and the proposed fix; do not apply a risky fix without approval.

## Outputs

- Failure classification
- Verified post-failure state
- Checkpoint record
- Root cause note

## Acceptance checks

- No write was repeated before reading state
- Retries are counted and bounded
- A permission failure stopped only the affected action
- The checkpoint is enough for someone else to resume

## Limitations

- Bounded retries are not a licence to hammer a service; back off and stop
- Never retry through a captcha, rate limit or security challenge

## Sources

- GitHub push protection — https://docs.github.com/en/code-security/concepts/secret-security/push-protection — read-back and verification habits for irreversible actions

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
