# Finding contract — source-first-security-audit

## Three verdicts, not three confidence levels

**confirmed**
- A complete source trace plus a bounded observed result.
- Fields: root cause, intended behaviour, conditions, execution, observed result, remediation, severity, confidence.
- Only confirmed records carry a severity.

**needs_validation**
- A real boundary hypothesis blocked by one exact fact the source cannot show.
- Fields: claimed root cause, trace, evidence, blockers, validation plan with a local and/or deployment step.
- No severity. Never a parking place for a guess.

**rejected**
- A candidate disproved during validation, kept so a later run does not re-litigate it without new evidence.

## Trace shape

Start at the entrypoint, end at the sink, use propagation only in between. Every step carries file:line. Every record carries a stable fingerprint derived from the source, so the same root cause keeps its identity across runs.

## Severity anchors

| Severity | Anchor |
|---|---|
| critical | Unauthenticated code execution, full data-store access, takeover of arbitrary accounts |
| high | An explicit control fully defeated with real consequences: auth bypass, cross-tenant read or write, stored script execution against other users |
| medium | A real boundary violation with limited blast radius or uncommon preconditions |
| low | Non-secret internal disclosure, or effort far exceeding the gain |
| informational | True but minimal; useful as a precondition inside a larger finding |

The high/medium test: does the demonstrated result fully defeat an explicit control for an action with real consequences, or only weaken it?

## Keep or drop

Keep a candidate only with all six: the attacker, the input they control, the path with file:line at each step, the missing or wrong control, the affected asset, and the result.
