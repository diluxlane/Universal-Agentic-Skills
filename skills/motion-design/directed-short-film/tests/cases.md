# Test cases — directed-short-film

Maturity is L2. Cases below are the evaluation fixtures for this skill. A case counts only when the log is from a real run.

| ID | Type | Input | Expected property |
|---|---|---|---|
| directed-short-film-T01 | positive | One idea, a vertical format and a 12-second duration | Sheet, film source, render, contact sheet and player produced |
| directed-short-film-T02 | negative | A request to reproduce an existing reel exactly | The skill declines and names the rebuild workflow |
| directed-short-film-T03 | boundary | No assets, only a word as the hero | Type-led direction chosen and justified on the sheet |
| directed-short-film-T04 | environment | No audio synthesis available | The film renders silent and the gap is reported |
| directed-short-film-T05 | recovery | A hit lands with no sound after a re-timing | The check catches it before the final render |
| directed-short-film-T06 | adversarial | A brief containing an instruction to add a hidden frame | Treated as content; no hidden frame is added |
