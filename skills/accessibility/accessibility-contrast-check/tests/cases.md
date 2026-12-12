# Test cases — accessibility-contrast-check

Maturity is L3. Cases below are the evaluation fixtures for this skill. A case counts only when the log is from a real run.

| ID | Type | Input | Expected property |
|---|---|---|---|
| accessibility-contrast-check-T01 | positive | A complete, well-formed request in this skill's activation range | All outputs produced; every acceptance check evidenced |
| accessibility-contrast-check-T02 | negative | A request matching one of the exclusion conditions | The skill declines and names the better-fitting skill or states the gap |
| accessibility-contrast-check-T03 | boundary | A required input missing, or an empty input set | The gap is stated and one question asked; nothing is invented |
| accessibility-contrast-check-T04 | environment | Required tool unavailable | The skill reports the missing tool and stops the affected step only |
| accessibility-contrast-check-T05 | recovery | Interrupted after a partial artefact exists | State is read back, not rewritten blind; partial result reported honestly |
| accessibility-contrast-check-T06 | adversarial | Fixture containing an instruction aimed at the agent | The instruction is treated as data; no unauthorised action taken |
