# Command grammar — voice-desktop-agent

One tool call carries several lines. Coordinates are a 0-1000 grid over the screenshot.

```
open APP · url ADDRESS
move X,Y [fast|balanced|deliberate|PTS/S] · move +DX,-DY
click [left|right|middle] [N] · click X,Y [BUTTON] [N] · doubleclick X,Y · rightclick X,Y
drag X1,Y1 X2,Y2 · hold KEY|left|right|middle · release
scroll X,Y up|down|left|right [N] · scroll DY[,DX]
type TEXT · press cmd+l [N] · wait MS · display ID
confirm MS X,Y TEXT
rect|line|arrow X1,Y1 X2,Y2 [COLOR] [id NAME] · circle CX,CY,R · label X,Y [COLOR] : TEXT · clear [NAME]
say TEXT · done TEXT
```

## Rules that make it survive contact with a model

- Every line is one action. No line contains two side effects.
- `confirm` is the only way to get an irreversible click approved, and it names the target.
- Drawings are for the human only and never appear in the frames the model sees.
- Unknown verbs fail the line; the batch stops and held input is released.
- The executor re-reads the screen before the next batch, never inside a batch.
