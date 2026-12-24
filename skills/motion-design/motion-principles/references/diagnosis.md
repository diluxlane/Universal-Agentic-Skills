# Diagnosis table — motion-principles

| Symptom | Likely cause | Fix |
|---|---|---|
| Stiff | Linear or near-linear easing on everything | Ease-out on entry, ease-in on exit |
| Floaty | Duration too long for the element's weight | Cut duration 30-50%, keep the curve |
| Cheap | Overshoot on something that should be calm, or a default library ease | Remove bounce; choose the curve by intent |
| Mechanical | Identical duration and stagger everywhere | Vary by weight; cap the stagger |
| Jerky | Interrupting a CSS transition or keyframes | Spring from the current value |
| Late | Stagger longer than the group's duration | Cap stagger so items overlap |
| Weightless | No anticipation or follow-through on a big move | Add both, small and short |

## Duration by weight

| Element | Duration |
|---|---|
| Small control or icon | 120-200 ms |
| Card, panel | 200-350 ms |
| Full-screen or hero | 350-600 ms |
