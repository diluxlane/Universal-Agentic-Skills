# Security policy

## Reporting a vulnerability

Report privately through GitHub's security advisory feature on this repository. Do not open a public issue.

Include: what the issue is, how it could be triggered, what an attacker gains, and the smallest reproduction.

## What counts

- A skill whose instructions could cause data exfiltration, unauthorised action or secret disclosure.
- A script with an injection, path traversal or unsafe deserialisation issue.
- A dependency or bundled asset with a licence or provenance problem.
- An example containing real credentials or personal data.

## Response

1. The report is acknowledged and the affected skill is quarantined (removed from the registry) while it is assessed.
2. A fix is prepared in a branch and reviewed by someone who did not write it.
3. The changelog records the fix without disclosing an exploit recipe.
4. If a credential was exposed, the owner rotates it; this project never stores credentials.

## Scope limits

This is a documentation repository with three small Python scripts. It does not run a service, hold accounts, or store user data.
