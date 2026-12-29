# Quality checklist — vibe-coded-app-audit

Before the report goes out:

- [ ] The stack sheet names the checks that do not apply, with a reason each.
- [ ] The outside scan lists the request and the response for every fail.
- [ ] Each finding has a file and line, or a URL and response.
- [ ] Each critical and high finding has a demonstrated impact, or is marked unproven.
- [ ] No secret value appears anywhere in the report; the action is rotate, not quote.
- [ ] Every finding has a before/after fix, not advice.
- [ ] Passed checks are listed as passed; skipped checks are listed as not applicable.
- [ ] The score is computed from the findings actually reported.
- [ ] A re-scan result is included for anything claimed fixed, with the deployment state.
- [ ] Nothing was written to the audited system.

## When the audit is partial

Say what was not looked at, in the report, in one line. A partial audit presented as complete is worse than no audit.
