---
name: prompt-design
description: Write a prompt that specifies role, task, inputs, constraints, output shape and what to do when information is missing, then test it against a hard case.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "writing"
  permission_class: "R0"
---

# Prompt Design

Get a usable, repeatable output instead of a lucky one.

## When to use

- An instruction will be run more than once
- Output quality is inconsistent

## When not to use

- A one-off question

## Inputs

- The task and its success criteria
- The input shape
- The failure modes seen so far

## Prerequisites and tools

- Tools: `any`
- Permission class: R0
- Requires: clear-writing

## Procedure

1. State the task in one imperative sentence.
2. Give the minimum context that changes the output; drop the rest.
3. Define the output shape precisely: sections, length, format, tone.
4. Add the negative constraints that matter: what not to do.
5. Add the missing-information rule: ask, or state the assumption.
6. Add one worked example only if the shape is hard to describe.
7. Test on a hard case and on an empty case.
8. Revise the instruction, not the example, when it fails.
9. Version the prompt and record what changed.

## Outputs

- Prompt text
- Test results on hard and empty cases
- Version note

## Acceptance checks

- Output shape is unambiguous
- Missing-information behaviour is defined
- Tested on a hard case
- No example contradicts the instruction

## Limitations

- A prompt cannot add capability the model lacks
- Longer is not better; every line must change behaviour

## Sources

- Anthropic, prompt engineering overview — https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview — technique catalogue
- OpenAI, prompt engineering guide — https://platform.openai.com/docs/guides/prompt-engineering — message structure and instruction patterns

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
