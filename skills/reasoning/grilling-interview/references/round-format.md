# Round format — grilling-interview

## Question shape

```
Q1 - <short title>
<body: the decision, and the options if there are options>

-> <your recommended answer, with one line of why>
```

Word it so that "yes" accepts the recommendation. One decision per question. If a question's answer depends on another question still open, it belongs to a later round.

## Tree shape

```
goal
  decision A            settled
    decision A1         open (frontier)
    decision A2         blocked by A1
  decision B            settled
    decision B1         open (frontier)
```

Mark each node settled or open. The frontier is the set of open nodes whose parents are settled.

## Closing restatement

```
Will build: ...
Will not build: ...
Assumed (and why): ...
Open (and why it is open): ...
Confirm and I start.
```

## Failure modes

- **Asking what you can read.** A question whose answer is in the repository, the account or a public page.
- **Compound questions.** Two decisions in one, so a "yes" settles only one of them.
- **Recommendation-free rounds.** A list of questions with no opinion shifts the whole burden back to the person.
- **Starting in the gaps.** Work begins while a frontier is still open.
- **Endless rounds.** If the frontier is not shrinking, the tree is wrong or the goal is not agreed; say so.
