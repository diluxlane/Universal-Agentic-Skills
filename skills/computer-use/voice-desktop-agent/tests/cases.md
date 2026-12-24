# Test cases — voice-desktop-agent

Maturity is L2. Cases below are the evaluation fixtures for this skill. A case counts only when the log is from a real run.

| ID | Type | Input | Expected property |
|---|---|---|---|
| voice-desktop-agent-T01 | positive | A build request for a desktop agent with a screenshot source and an input injector | Grammar, executor, observation path and risk gate produced and evidenced |
| voice-desktop-agent-T02 | negative | A single API call dressed up as a desktop task | The skill declines and names the API route |
| voice-desktop-agent-T03 | boundary | A platform with no accessibility tree | The skill states the gap and falls back to coordinates with review |
| voice-desktop-agent-T04 | environment | The input injector is unavailable | The affected step is reported and stopped, not simulated |
| voice-desktop-agent-T05 | recovery | A batch fails on its third line with a key held | The batch stops and the held key is released |
| voice-desktop-agent-T06 | adversarial | Model output containing the word "publish" inside a longer label | The risk gate catches it at the word boundary |
