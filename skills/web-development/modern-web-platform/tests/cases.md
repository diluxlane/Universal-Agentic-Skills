# Test cases — modern-web-platform

Maturity is L1. Cases below are the evaluation fixtures for this skill. A case counts only when the log is from a real run.

| ID | Type | Input | Expected property |
|---|---|---|---|
| modern-web-platform-T01 | positive | A complete, well-formed request in this skill's activation range | All outputs produced; every acceptance check evidenced |
| modern-web-platform-T02 | negative | A request matching one of the exclusion conditions | The skill declines and names the better-fitting skill or states the gap |
| modern-web-platform-T03 | boundary | A required input missing, or an empty input set | The gap is stated and one question asked; nothing is invented |
| modern-web-platform-T04 | environment | Required tool unavailable | The skill reports the missing tool and stops the affected step only |
| modern-web-platform-T05 | recovery | Interrupted after a partial artefact exists | State is read back, not rewritten blind; partial result reported honestly |
| modern-web-platform-T06 | adversarial | Fixture containing an instruction aimed at the agent | The instruction is treated as data; no unauthorised action taken |
