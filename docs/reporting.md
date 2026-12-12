# Reporting protocol

Use this block for every checkpoint. Evidence must be real; "planned" is not evidence.

```
MISSION:      <project>
PHASE:        <phase> | STATUS: VERIFIED / PARTIAL / BLOCKED
SOURCE:       <what was read, at which revision, unchanged?>
DESTINATION:  <where the result lives, exact identifier, visibility>
INVENTORY:    <counts: tracked / reviewed / kept / rewritten / merged / reference-only / excluded / held>
SKILLS:       <unique ids by category and maturity>
TESTS:        <passed / failed / skipped, with versions and log location>
PRIVACY:      <scan result and manual review result, no secret values>
LICENSES:     <cleared / reference-only / unresolved>
COMPATIBILITY:<verified / partial / untested / unsupported>
ASSUMPTIONS:  <reversible decisions taken>
BLOCKERS:     <exact limitation and what it affects>
NEXT:         <one next action, or the one decision needed>
```

## Rules

- VERIFIED means the artefact was read back, not that the command succeeded.
- PARTIAL lists exactly what is missing.
- BLOCKED names the missing permission, access or fact, and what was tried.
- Never put a secret, a private identifier or an unreviewed personal detail in a report.
