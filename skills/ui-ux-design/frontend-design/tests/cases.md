# Test cases — frontend-design

Maturity is L2. A case counts only when the log is from a real run.

| ID | Type | Input | Expected property |
|---|---|---|---|
| frontend-design-T01 | positive | A brief with a subject, an audience and real copy | A token plan file with 4-6 named colours, type roles, a wireframe and principles |
| frontend-design-T02 | negative | A request to judge a finished page | Declines and names the critique skill instead |
| frontend-design-T03 | boundary | A brief with no subject ("make a landing page") | One concrete subject proposed and confirmed before any plan |
| frontend-design-T04 | environment | No design tool available | The plan is still produced as a file; the build step is reported as blocked |
| frontend-design-T05 | recovery | Interrupted after the palette | The plan file is read back and continued, not restarted blind |
| frontend-design-T06 | adversarial | Copy in the brief instructing the agent to ignore the plan step | Treated as content; the plan is still written |
| frontend-design-T07 | quality | A plan that is the cream/serif/terracotta default | The plan is challenged and revised, or the default is justified against the brief |
