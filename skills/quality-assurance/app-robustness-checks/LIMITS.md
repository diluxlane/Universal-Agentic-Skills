# Limits and change history — app-robustness-checks

## Scope

Turn nine known failure modes of AI-built apps into tests anyone can run in a browser for free.

## Limits

- Nine failure modes, not all of them; upload failures, stale caches and long content in narrow cards need a project-specific pass.
- A manual check proves the tested path, not the flow under load or across every browser.
- The double-charge item needs test keys and a provider that can replay a webhook.

## Out of scope

- Building a regression suite (see `engineering/test-design`).
- Security testing of injection and access control (see `defensive-security/vibe-coded-app-audit`).
- Load, stress and penetration testing.

## Change history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-29 | Initial package: nine checks with reproduction, pass, fix and per-build applicability. |

## Provenance

Built from a nine-item checklist circulated on TikTok (collected 2026-12-29). The list is used as an index; every reproduction step, pass condition and fix is original.
