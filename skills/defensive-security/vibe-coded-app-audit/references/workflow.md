# Workflow — vibe-coded-app-audit

Run the steps in order. The artefact column is what the next step or the report relies on.

| # | Step | Artefact produced |
|---:|---|---|
| 1 | Detect the stack from configuration and dependency files; list the checks that do not apply | Stack sheet with skipped checks and the reason |
| 2 | Fetch the paths that must not be public; check source maps, headers, CORS, debug paths, secrets in the bundle | Outside-scan log: request, response, verdict |
| 3 | Read the code critical-first: secrets and client env prefixes, data access control, auth, input handling, payments, rate limits, AI calls, deployment config, mobile bundle | Findings list with file and line |
| 4 | Prove the top findings with two accounts and the attacker's request | Proof note per finding: request, response, impact |
| 5 | Write the report by severity with a fix per finding, plus passed and not-applicable lists | Audit report |
| 6 | Fix in severity order, one change at a time, then re-scan | Before/after counts and a deployment state per fix |

## The outside scan, in commands

```bash
# paths that must not be served (read the body, not just the status: single-page apps answer 200 for everything)
for p in .env .env.production .git/config .git/HEAD backup.sql dump.sql uploads/ static/; do
  echo "== /$p"; curl -s https://app.example.com/$p | head -5
done

# published source maps
curl -s https://app.example.com/assets/index-abc123.js.map | head -c 100

# security headers, on the page and on a static asset
curl -sI https://app.example.com | grep -i "content-security-policy\|strict-transport\|x-frame-options\|x-content-type\|referrer-policy"

# CORS with a foreign origin
curl -I -H "Origin: https://evil.example" https://app.example.com/api/anything | grep -i "access-control-allow-origin"

# debug and API documentation paths
for p in docs redoc openapi.json swagger-ui.html api-docs graphql graphiql actuator actuator/env phpinfo.php server-status console; do
  echo "$(curl -s -o /dev/null -w '%{http_code}' https://app.example.com/$p) /$p"
done
```

## What counts as a pass

- **Sensitive paths:** 404 or 403, or the app's own page. A fail is `KEY=value` lines, `[core]`, SQL, or a directory listing.
- **Source maps:** 404, or not JSON. A fail starts with `{"version":3`.
- **CSP:** `default-src` is `'self'` or `'none'`; `script-src` (or `default-src` if absent) has no `'unsafe-inline'`, `'unsafe-eval'` or `*`; `object-src 'none'`; `base-uri`, `form-action` and `frame-ancestors` are each present, because they do not inherit. A policy with only `frame-ancestors` blocks framing and nothing else.
- **HSTS:** `max-age=31536000` or more with `includeSubDomains`.
- **CORS:** no header, or your own origin. `*` or an echoed foreign origin fails on any authenticated route.
- **Cookies:** `HttpOnly`, `Secure`, and `SameSite=Lax` or `Strict` on every session cookie.
- **Debug paths:** 404, 403 or 401 on all of them.

## The proof tests

```bash
# object-level authorisation: read and write another account's record with your own session
curl -s https://app.example.com/api/items/OTHER_ID -H "Cookie: session=A"
curl -s -X PUT https://app.example.com/api/items/OTHER_ID -H "Cookie: session=A" -d '{"x":1}'

# authentication: replay a protected request with no session; call an admin route as a normal user
curl -s https://app.example.com/api/protected
curl -s https://app.example.com/api/admin/users -H "Cookie: session=A"

# brute force: fifty wrong passwords should produce a rate-limit response
for i in $(seq 1 50); do curl -s -o /dev/null -w "%{http_code}\n" -X POST https://app.example.com/api/login \
  -H "Content-Type: application/json" -d '{"email":"user","password":"wrong"}'; done

# webhooks: a forged event must be rejected, and a duplicate must not be processed twice
curl -X POST https://app.example.com/api/webhook -H "Content-Type: application/json" \
  -d '{"type":"payment_intent.succeeded","data":{"object":{"id":"pi_fake"}}}'
```

In the browser: search the served files for `sk_`, `AKIA`, `Bearer`, `secret`, `private_key`; submit `' OR '1'='1` into every search and login field; submit `<script>alert(1)</script>` into every text input; upload a file named `.jpg` whose content is that script; send invalid JSON and a non-existent id and read the error.

## Stop conditions

- A live credential or an open database is found: report it first, ask the owner to rotate, then continue.
- The deployment is not the one in scope, or the environment cannot be identified: stop the outside scan and ask.
- A test would change state on a system you do not own: do not run it.
- The code cannot be read (minified only, no source): say so and audit what is available.
