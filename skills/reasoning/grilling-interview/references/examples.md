# Worked interview — grilling-interview

## The request

"We need a booking page for the workshop. Can you build it this week?"

## The tree

```
goal: a booking page this week
  what the page must do            open (frontier)
  who books                       open (frontier)
  what happens on submit          open (frontier)
  what content exists today       open (frontier)
  deadline and sign-off           open (frontier)
  payments                        blocked by "what happens on submit"
  reminders and cancellations     blocked by "what happens on submit"
```

## Round 1 (frontier only)

> Q1 - The page's job: book a repair, or book a slot for a consultation first?
> -> Book the repair. The workshop already quotes after seeing the object, so a consultation first adds a step with no information.
>
> Q2 - Who books: existing customers, or anyone?
> -> Anyone, with name and phone only. Requiring an account would lose the walk-in trade.
>
> Q3 - What happens on submit: a request the workshop confirms, or a confirmed slot?
> -> A request. The workshop has two benches and no live calendar; a confirmed slot would double-book.
>
> Q4 - What content exists today: photographs, prices, opening hours, the workshop's own words?
> -> I will check the current site and the business profile myself before round 2; only tell me what is missing from them.

Facts I looked up rather than asked: current opening hours and the address (business profile), the existing photographs (current site), the average repair price range (published price list).

## Round 2 (after the answers)

> Q1 - Payment: deposit at booking, or pay at collection?
> -> Pay at collection. A deposit needs a payment provider account and a refund policy that does not exist yet.
>
> Q2 - Cancellations: does the customer need a way to cancel, or do they call?
> -> Call, with the number shown on the confirmation. A self-service cancellation needs a customer account.

## Closing

> Will build: one page, name and phone, object description, preferred day, submit as a request; confirmation text with the workshop's number.
> Will not build: payments, accounts, live availability, self-service cancellation.
> Assumed: opening hours and address from the business profile, checked today.
> Open: none.
> Confirm and I start.

The whole interview is two rounds and seven questions. The two blocked decisions arrived in round 2 because round 1 settled their prerequisite.
