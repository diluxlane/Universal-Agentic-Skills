# Security

## Reporting

Open a private security advisory on the repository, or contact the maintainers through the address in `SECURITY.md`. Do not open a public issue for a vulnerability.

## Scope

This repository is Markdown plus three small Python scripts. The realistic risks are:

- **Prompt injection through skill content.** A skill is an instruction file. If someone contributes a skill that tells the agent to exfiltrate data, that is a supply-chain attack on the library.
- **Tool confusion.** A skill that names a tool the host does not have can cause a host to improvise. Adapters must refuse rather than improvise.
- **Secret leakage through examples.** Examples must use placeholders, never real keys.

## Controls in place

- Every skill is reviewed as text before merge; there is no executable content in skills.
- `scripts/validate.py` scans the whole tree for token patterns, private-key blocks, absolute home paths, email addresses and phone numbers.
- The identifier scan is a gate, not a proof: manual review is still required, because a scanner cannot recognise a person's name.
- CI runs the validator and the tests on every change.

## What this project will not do

- No jailbreak or bypass content.
- No credential handling beyond "use a secret store".
- No offensive security tooling without written authorisation.
- No watermark or access-control circumvention.
