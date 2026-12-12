---
name: csv-data-quality
description: Check a tabular dataset before analysing it: schema, types, missing values, duplicates, outliers, encoding and units, and write the checks as reproducible code.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "data-analysis"
  permission_class: "R2"
---

# Csv Data Quality

Stop an analysis from being built on a misread column.

## When to use

- A CSV or sheet is being analysed or reported on
- A number from a table will be quoted

## When not to use

- Data already validated by its owner with a documented schema

## Inputs

- The file
- What each column is supposed to mean

## Prerequisites and tools

- Tools: `python3`
- Permission class: R2
- Requires: evidence-verification

## Procedure

1. Read the header and confirm the delimiter and encoding.
2. Check column count per row; find ragged rows.
3. Infer types and flag mixed-type columns.
4. Count missing values per column and decide: drop, impute, or ask.
5. Find duplicate rows and duplicate keys.
6. Check numeric ranges for impossible values and units.
7. Check date formats and time zones explicitly.
8. Write the checks as a script so the result is reproducible.
9. Report the checks and what was changed, before any conclusion.

## Outputs

- Data quality report
- Reproducible check script
- Cleaning decisions

## Acceptance checks

- Types checked, not assumed
- Missingness counted before imputation
- Units confirmed
- Checks are re-runnable

## Limitations

- Cleaning changes results; record every change
- Correlation is not causation in any summary

## Sources

- pandas documentation — https://pandas.pydata.org/docs/ — reference for the operations used in the checks
- RFC 4180, CSV format — https://www.rfc-editor.org/rfc/rfc4180 — the format's actual rules on quoting and line breaks

See `references/` for the workflow, worked examples, quality checklist and source notes. See `LIMITS.md` for scope and change history.
