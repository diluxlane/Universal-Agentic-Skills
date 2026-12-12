---
name: figma-and-design-tokens
description: Component libraries, variables and design tokens, and how a token set survives hand-off to code.
type: knowledge
metadata:
  version: "1.0.0"
  maturity: "L1"
---

# Figma And Design Tokens

## Tokens

- A token is a named decision: colour, space, radius, type size, elevation.
- Two layers: primitives (raw values) and semantic tokens (what they mean). Components reference semantic tokens only.
- Name by role, not by value: `text-muted`, not `grey-500`.

## Components

- Variants for state, not for one-off layout differences.
- Auto layout everywhere; fixed positions break on real content.
- Every component needs its empty, loading and error state.

## Hand-off

- Tokens export as JSON and are consumed by code, not retyped.
- The design file and the code use the same names.
- A visual diff between design and build is part of delivery, not an optional extra.

## Using this module

This is knowledge, not an executable procedure. It supports the domain skills that reference it. Where a procedure is needed, use the skill, not this page.

## Sources

Compiled from freely available public material and general professional practice; specific claims are attributed in the domain skills that cite this module. Verify any standard before relying on a threshold.
