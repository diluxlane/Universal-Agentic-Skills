---
name: vibe-coded-app-audit
description: Audit an application built with heavy AI assistance for the holes that pattern reliably leaves, in the order that finds them fastest - detect the stack, scan the deployed app from outside for what code cannot show, audit the code critical-first, prove the top findings with the requests an attacker would send, then fix one change at a time and re-scan.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "defensive-security"
  permission_class: "R1-R2"
---

# Vibe-coded app audit

Audit code and a deployment that an AI assistant largely wrote. The method is a pass with a fixed order and a proof step, not a checklist read top to bottom.

## When to use

- An AI-built app is about to go live, take its first real user, or take its first payment.
- A build is being handed to a paying client and someone has to say whether it is safe.
- Someone asks "is this safe", "check my code", "audit this" or "can someone hack this".
- A codebase arrived from elsewhere and its security posture is unknown.

## When not to use

- Writing a new feature: use a prevention-first hardening method instead, then this audit before release.
- A formal security review that needs a finding contract and a coverage ledger: use `source-first-security-audit`.
- Systems you are not authorised to test, or a third party's product outside a published scope.
- Pure infrastructure review with no application code.

## Inputs

- The repository, or the files that handle auth, data access, payments and configuration.
- The deployed URL (staging is acceptable; say what it is) and the API origin if it differs.
- Which parts are in scope: whole app, or a named area.
- Whether test accounts may be created, and on which environment.

## Prerequisites and tools

- Read access to the code and permission to make read-only requests to the deployment.
- `curl` for the outside checks; a browser for the client-side checks.
- Optional: a secret scanner, a dependency auditor and a SAST tool. Any of the candidates in `tools/catalog.md` may be used; none is required, and none replaces the manual proof step.
- Permission class R1-R2: reading and read-only requests are fine; anything that changes state on a live system is not, and testing someone else's system needs written authorisation.

## Procedure

1. **Detect the stack and skip what does not apply.** Framework, package manager, database or backend service, auth provider, storage, AI SDK, payment provider, deployment target. A static site has no row-level security and a Python API has no server actions.
2. **Scan the deployment from outside, read-only.** Fetch the paths that should not be public (`.env`, `.git/config`, backups, uploads), check whether source maps are published, read the security headers on both the page and a static asset, test CORS with a foreign origin, list the debug and API-documentation paths the framework leaves on, and look for secret keys in the served JavaScript. These are the findings code review cannot see, because the host or CDN adds or omits them.
3. **Audit the code critical-first.** Secrets and client-side environment prefixes; database access control; authentication and authorisation; data access and input validation; payments; rate limiting; AI integration; deployment configuration; mobile bundle. Stop and report immediately if a live credential or an open database is exposed.
4. **Prove the top findings by hand.** Two accounts you control, the attacker's request, the observed result. A finding without a demonstrated impact stays a suspicion.
5. **Report by severity with a fix each.** File and line, what an attacker could do, and the before/after change. State what passed and what did not apply.
6. **Fix in severity order, one change at a time, then re-scan.** A fix that exists only locally is unverified until it is deployed; say so.

## Outputs

- Findings by severity, each with location, concrete impact and a fix.
- A project score out of 100 with the checks run and the checks skipped.
- The outside-scan evidence: the exact requests and what came back.
- A short list of what could not be checked and why.

## Acceptance checks

- Every finding names a file and line, or a URL and response.
- Every critical and high finding has a demonstrated impact, or is labelled unproven.
- Secrets found are reported as rotate-first, and the value is never printed.
- Checks that do not apply are listed as not applicable, not as passed.
- A re-scan after fixes shows the before and after counts.
- Nothing was written to the audited system.

## Limitations

- A clean outside scan proves nothing about access control, injection or payments; those need the code and the manual tests.
- SAST output is candidates, not proof.
- The score is a communication device, not a measurement of risk.
- Testing beyond your own or authorised systems is out of scope, always.

## Sources

- OWASP Top Ten — https://owasp.org/www-project-top-ten/ — the failure classes this pass is organised around
- OWASP ASVS — https://owasp.org/www-project-application-security-verification-standard/ — verification levels behind the severity order
- OWASP secrets management cheat sheet — https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html — handling a discovered secret
- Supabase row level security — https://supabase.com/docs/guides/database/postgres/row-level-security — policy patterns and the open-policy mistakes
- Firebase security rules — https://firebase.google.com/docs/rules — default-open rules and field validation
- Stripe webhook signatures — https://docs.stripe.com/webhooks/signature — verification and idempotency
- MDN, Content Security Policy — https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP — what a policy must actually contain
- GitHub Docs, secret scanning and push protection — https://docs.github.com/en/code-security/secret-scanning — what scanning catches and misses
- Method lineage: four independent public agent skills for vibe-coded security audits and a set of editor security rules were read and merged into this pass; the method is restated in original words and the sources are recorded in `references/sources.md` and `CREDITS.md`.

See `references/` for the full check list, the outside-scan commands, worked examples and the source notes. See `references/ship-check-20.md` for the 20-item ship check that turns the common failure labels - secret keys in code, an open database, any password works, no limit on tries, users seeing each other's data, `/admin` by guessing, trusting the client, uploads, no second factor, a live test account, error messages, copied code, stale deployments, skipped payments, the AI chatbot, plain text, admin-by-signup, never updating, no backup, no idea - into one test each with a pass and a fix. See `LIMITS.md` for scope and change history.
