# Quality checklist — error-recovery-and-checkpoints

| Check | How to evidence it |
|---|---|
| No write was repeated before reading state | A named artefact, log line, screenshot or source reference in the delivery report |
| Retries are counted and bounded | A named artefact, log line, screenshot or source reference in the delivery report |
| A permission failure stopped only the affected action | A named artefact, log line, screenshot or source reference in the delivery report |
| The checkpoint is enough for someone else to resume | A named artefact, log line, screenshot or source reference in the delivery report |

A delivery is VERIFIED only when every row has evidence. PARTIAL means some rows have evidence and the rest are named. BLOCKED means a critical row cannot be evidenced.
