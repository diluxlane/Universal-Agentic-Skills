---
name: web-performance
description: What page speed actually measures, and the changes that move it.
type: knowledge
metadata:
  version: "1.0.0"
  maturity: "L1"
---

# Web Performance

## The measured signals

- **LCP** — when the largest visible element renders.
- **INP** — responsiveness to real interactions.
- **CLS** — unexpected layout shift.

## The changes that move them

- Serve images at the size they are displayed, in a modern format, with explicit dimensions.
- Load critical CSS inline or early; defer the rest.
- Avoid layout-shifting late content: reserve space for ads, embeds and fonts.
- Ship less JavaScript before interaction; the fastest script is the one not sent.
- Cache static assets with content hashes.

## What does not help much

Micro-optimising a single function while shipping a megabyte of framework. Measure the whole page before optimising a part.

## Honest reporting

Lab scores and field data differ. Say which one you measured.

## Using this module

This is knowledge, not an executable procedure. It supports the domain skills that reference it. Where a procedure is needed, use the skill, not this page.

## Sources

Compiled from freely available public material and general professional practice; specific claims are attributed in the domain skills that cite this module. Verify any standard before relying on a threshold.
