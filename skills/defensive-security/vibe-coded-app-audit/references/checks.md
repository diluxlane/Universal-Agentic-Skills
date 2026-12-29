# Check list — vibe-coded-app-audit

Severity decides the order. Fix in this order, not in file order.

| Score | Level | Action |
|---|---|---|
| 10 | Critical | Fix before deploying |
| 8-9 | High | Within a day |
| 6-7 | Medium | Within a week |
| 4-5 | Low | When convenient |
| 1-3 | Informational | Consider |

## Critical

1. **Secrets in source or in the bundle (10).** Search all source, excluding dependency and build directories, for `sk-`, `sk_live_`, `ghp_`, `github_pat_`, `AKIA`, `xox[baprs]-`, an assigned `api_key`/`secret`/`password`/`token` of eight characters or more, a connection string with credentials, a bearer token, or a private key block. Then check that no environment file is tracked and that `.env` is ignored. A secret that was ever committed is burned: rotate it.
2. **Client-side environment prefixes (10).** Build tools inline prefixed variables into the browser bundle: `NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`, `REACT_APP_`. Anything under those prefixes is public. Publishable keys and the project URL may be client-side; a service-role key, a secret key, a model API key, a database URL or a signing secret never are. A service-role key in the bundle defeats every row-level policy.
3. **Hand-rolled or weak authentication (9).** Passwords hashed with MD5, SHA-1 or plain SHA-256; session state assigned straight from the request body; tokens in local storage; a signing call with no verification path. Password hashing is bcrypt, Argon2 or scrypt.
4. **Injection and unsafe execution (10).** Query strings built by concatenation or template interpolation, raw query escape hatches, `eval`, a shell call with request data, `dangerouslySetInnerHTML` or an equivalent raw HTML sink.
5. **Database access control (9-10).** Row-level security enabled on every table; no policy that is `true` or "any authenticated user" for read, update or delete; ownership scoped to the row owner; a `WITH CHECK` clause on insert and update so ownership cannot be reassigned; sensitive columns in a private schema or behind column privileges; storage buckets with their own policies. Document-store rules: require authentication, scope to the user id, validate fields, and remember that nested collections do not inherit.
6. **Ignore coverage (8).** Environment files, dependency directories, build output, key and certificate files, credential files, editor and OS noise.
7. **Wildcard CORS (8).** `*`, `true`, or reflecting the request origin on an authenticated route.

## High

8. **Authorisation enforced server-side everywhere.** Token verification that checks the signature (not a decode), rejects the unsigned algorithm, and validates issuer, audience and expiry. Middleware alone is not enough: server actions and route handlers are public endpoints. Whole database objects are never passed to client components.
9. **Object-level authorisation.** Every endpoint that takes a user-scoped id checks that the row belongs to the caller, on read and on write.
10. **Payment integrity.** Prices looked up server-side, never taken from the request; webhook signatures verified against the raw body; handling idempotent per event id; subscription state re-checked server-side.
11. **Rate limits where money or credentials are at stake:** login, registration, password reset, one-time codes, model calls, email and SMS sending, uploads, webhook-like endpoints. Counters live where the client cannot write them.
12. **Storage buckets** private by default, listing disabled.
13. **Inbound webhooks** verified, every provider.
14. **Password reset** tokens single-use, expiring and unguessable.
15. **Admin routes** check permission on the server, not by hiding the button.

## Medium

16. **Input validation at the boundary,** then parameterised queries or ORM methods. Validate types before an ORM filter object is passed, or operator injection turns a filter into a wildcard. Never spread a request body into a create or update.
17. **Output encoding** for any HTML, and no raw HTML sink with user content.
18. **Server-side request forgery:** any feature that fetches a user-supplied URL rejects loopback, link-local, private ranges and the metadata address before the request.
19. **CSRF** protection on state-changing routes.
20. **Dependencies that exist and are what they claim:** check every unfamiliar package on the registry (age, downloads, maintainer, look-alike names), then run the audit.
21. **Outdated dependencies** with known advisories.
22. **Open redirects** limited to a known path list.
23. **Debug statements** that log tokens or user objects, and debug mode on in production.
24. **Uploads:** type checked by content, size capped, renamed, served from another origin or as a download.
25. **Errors** generic to the client, detailed only in server logs.
26. **Model integration:** keys server-side, a spend cap per user and per day, user input sanitised before it enters a prompt, model output treated as untrusted (encoded, never evaluated, never used to build a query or a shell command), tool-call arguments validated against a schema allowlist.

## Production readiness

27. **Source maps off, debug off, repository metadata unreachable, environments separated** (preview deployments do not use production keys).
28. **Every route protected consistently,** not the ones someone remembered.
29. **Email sending** on a domain you control with authentication records, so the app is not a relay.
30. **Account deletion and data export, backups with a tested restore, a secret rotation schedule, upload caps, and an audit log** of security-relevant actions.

## If there is time for five tests only

The database is not publicly queryable; API routes reject unauthenticated requests; no secret is in version control; another user's data cannot be reached by changing an id; no secret key is visible in the browser.
