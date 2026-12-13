---
name: choosing-agent-automation
description: Compare fixed automation with model-directed steps without relying on a particular agent platform.
type: knowledge
metadata:
  version: "1.0.0"
  maturity: "L1"
---

# Choosing agent automation

A fixed workflow follows a known sequence. An agent can choose a next step based on what it observes. The difference is useful only when the right sequence genuinely depends on the evidence: predictable work can remain fixed; uncertain work can allow bounded choices. A simple lookup does not need an agent loop.

For example, validating that a set of fictional catalogue entries has a title and price is a fixed check. Looking for the cause of a missing field may need a bounded search. Decide which sources the search may use, what a correct finding looks like, and what to report if the search cannot establish an answer. Tool access or a plausible result does not itself authorize changes.

Reference: [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents), linked for the architectural distinction. No text, diagrams or code reproduced.
