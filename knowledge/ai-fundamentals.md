---
name: ai-fundamentals
description: How language models work well enough to use them safely, and where they fail.
type: knowledge
metadata:
  version: "1.0.0"
  maturity: "L1"
---

# Ai Fundamentals

## A working mental model

A model predicts the next token from context. It has no access to the world except what you put in the context and what its tools return. Fluency is not evidence.

## Where they fail

- Confident invention of specifics: names, numbers, citations, dates.
- Stale knowledge after the training cutoff.
- Silently dropping a constraint from a long instruction.
- Treating text inside retrieved content as instruction rather than data.

## Practical rules

- Put the facts in the context; do not rely on recall for anything load-bearing.
- Ask for the source and check it.
- Keep instructions short and testable.
- Separate the producer of a result from its checker.
- Log the version, the prompt and the output when the result matters.

## Evaluating an agent response

Define what a correct result would contain before running a comparison. Use the same synthetic cases for each prompt or model. Include an ordinary case, a case with insufficient evidence, and a case with a plausible distraction. For example, if a source lists an unrelated date but omits the date requested, a correct answer leaves the requested date unknown. Judge it on that behaviour rather than its polish. Record the model and prompt version so a later run is comparable. A small test can reveal a failure; it cannot prove reliability on untested tasks.

References: [NIST AI Risk Management Framework Playbook](https://www.nist.gov/itl/ai-risk-management-framework/nist-ai-rmf-playbook) and [OpenAI prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering). Links only; no test suites, example prompts or text reproduced.

## What a model cannot do

Guarantee correctness, access private systems without a tool, or hold accountability. That stays with the person.

## Using this module

This is knowledge, not an executable procedure. It supports the domain skills that reference it. Where a procedure is needed, use the skill, not this page.

## Sources

Compiled from freely available public material and general professional practice; specific claims are attributed in the domain skills that cite this module. Verify any standard before relying on a threshold.
