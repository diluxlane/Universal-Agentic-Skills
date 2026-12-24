---
name: interaction-laws
description: The perception and behaviour rules that settle interaction decisions, each with the number behind it: Fitts on target size, Hick on how many options a screen offers, Miller on chunking, Doherty on the response threshold, Jakob on convention, Tesler on who absorbs complexity, plus Zeigarnik, Peak-End and Serial Position, and the patterns they govern (navigation, search, forms, feedback, loading, gestures, onboarding, error recovery) including writing a component as a state machine. Use when a screen offers too much at once, an action is hard to hit, the product feels slow, an error has to be worded, or one interaction must be specified for engineering.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "ui-ux-design"
  permission_class: "R0-R1"
---

# Interaction laws

Every small interaction decision has a rule with a number behind it: how big a target is, how many options a screen can offer, what to show while data loads, what an error says. This skill keeps the rules and drops the folklore around them.

A law is only useful when it changes a decision. If two options survive the law equally, the law was not the tiebreaker and should not be cited as one.

## The laws and the decision each settles

| Law | What it says | Number worth knowing | What you change |
| --- | --- | --- | --- |
| Fitts | Time to hit a target rises with distance and falls with size | 44 by 44 points minimum on iOS, 48 by 48dp on Android; a target at the screen edge is effectively infinite in depth | Size, spacing and placement of controls; keep frequent actions in the thumb arc |
| Hick | Decision time grows with the logarithm of the options offered | Roughly 150ms added per doubling of choices | How many options are visible at once; move the rest behind progressive disclosure |
| Miller | Working memory holds a small number of chunks | 7 plus or minus 2 in the 1956 paper, closer to 4 in later replication | Group fields, menu items and steps into chunks; never cite 7 as a target |
| Doherty | Flow survives while response stays under the threshold | 400ms to keep attention, 100ms to feel instant | The performance budget, and what is shown during the gap |
| Jakob | People expect your product to work like the ones they already use | Most of their time is spent elsewhere | Whether to innovate on a familiar pattern, and only where it pays |
| Tesler | Complexity is conserved; someone has to absorb it | Not quantifiable, and not free to shift either | Whether the product or the user carries the work, decided deliberately |
| Zeigarnik | Unfinished tasks stay mentally active | No fixed number | Progress indicators, saved drafts, resume points |
| Peak-End | A flow is remembered by its most intense moment and its end | No fixed number | Completion, celebration and cancellation moments |
| Serial Position | First and last items in a sequence are recalled best | No fixed number | Order of menu items, list rows and steps |

The last three carry no number because none exists as a design rule. Saying so is part of using them honestly.

## Patterns that follow

- **Navigation**: tabs for a small flat set, a drawer for a large one, hierarchy for depth. The test is product structure against user task, not aesthetics.
- **Search**: the query field, the zero-results state, refinement and result presentation are four separate designs. Zero results is the one most often left undesigned.
- **Forms**: field order, grouping, validation timing, completion. Validate on blur rather than on every keystroke, and never clear what the user typed.
- **Feedback**: every action that changes state gets an acknowledgement. Silence reads as a failed click.
- **Loading**: under 100ms show nothing; to about a second, an indicator; beyond that, a skeleton that matches the coming layout, or an optimistic update when the write is safe to assume.
- **Gestures**: a gesture nobody can discover is not a shortcut, it is a hidden feature. Pair it with a visible control.
- **Onboarding**: time to first value over completeness; progressive disclosure over a tour.
- **Errors**: say what happened, why if it helps, and the specific next action. The system owns its own failure.
- **Conversational surfaces**: design recovery for the misheard case before the happy path, and keep a graphical fallback.

## Modelling a component as a state machine

When a component has states that interact, prose stops working. Write the machine: states, events, transitions, guards, and the actions attached to each transition. The payoff is that impossible states become visible (loading and error at once) and engineering gets something it can test rather than a description to interpret.

Worth writing down: a form (idle, editing, validating, submitting, success, error), a fetch (idle, loading, success, error, retrying), authentication, and a multi-step wizard with a review step.

## The emotional layer

Correctness is the floor. Above it sits whether the interface behaves like something made by a person who thought about how this moment feels. The method: name the felt state, find the physical analogue, extract the behavioural property (weight, resistance, speed, recovery arc, rhythm), then apply it to one layer you control (easing, delay, copy tone, colour temperature, spacing, duration).

Three rules that survive outside that method: heavy news arrives slowly and good news can be instant; after an error leave 300 to 600ms before the next prompt so recovery is not rushed; a micro-win that goes unacknowledged reads as indifference.

## Order of work

1. Name the decision the law is supposed to settle.
2. Find the number, and check it against the platform being shipped on.
3. Change one thing, not five.
4. If the component has more than four states, write the state machine.
