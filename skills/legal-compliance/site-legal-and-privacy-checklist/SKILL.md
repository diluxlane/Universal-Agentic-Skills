---
name: site-legal-and-privacy-checklist
description: A 20-item legal and privacy pass for a site or app before it takes a real user, written as tests rather than labels - the five documents (privacy policy, terms, refunds, cookies, consent banner) and the check that each matches what the site actually does, form consents, data minimisation, third-party SDK audit, dark patterns, hidden fees, fake reviews, unsupported claims, alt text, colour contrast, keyboard navigation, business details, children's age consent, unsubscribe, stock-image licences and a working deletion route. Each item carries the test, the free way to run it, what passing looks like, the fix when it fails, and where it applies (static site, app with a backend, community platform, store), plus what a small Sri Lankan controller has to do before the PDPA processing duties start on 1 January 2027.
metadata:
  version: "1.0.0"
  maturity: "L2"
  category: "legal-compliance"
  permission_class: "R1-R2"
---

# Site legal and privacy checklist

A published policy is a claim; the deployed site is the evidence. Every item below is checked against what the site actually does - the fields it collects, the tags it loads, the buttons it shows, the emails it sends. A privacy page that describes a different site from the one deployed is worse than no page: it is a written record of the gap.

## When to use

- Before a site or app goes live, takes its first real user, or is signed off by a client.
- Whenever a form, checkout, newsletter, analytics tag, chat widget or upload is added.
- When someone asks "is this legal", "do I need a privacy policy", or "will this get me in trouble".

## When not to use

- A formal legal opinion, a contract review, or a regulated sector (health, finance, legal, education) without a lawyer.
- A pure security review: use `defensive-security/vibe-coded-app-audit` and `defensive-security/permission-and-secret-hygiene`.
- Writing the policies as a paid legal service.

## Inputs

- The deployed URL, and the repository if there is one.
- Every form, and where each one sends its data.
- The vendor list: host, database, forms, email, payments, analytics.
- The business's legal name, address and registration details.

## Prerequisites and tools

- A browser with DevTools (Network, Application > Cookies, Rendering).
- Free: axe DevTools for contrast and structural checks, the site's own test mode for a purchase, one test email address.
- Permission class R1-R2: reading the site and submitting your own test data is fine; do not create accounts or place orders on a system you are not authorised to test.

## Procedure

1. **Inventory first.** Every page, every form, every tag, every email, every asset. Ten minutes with the network panel open produces the whole list, and every item below is checked against it.
2. **Documents, and whether they are true.**

| # | Item | The test | Passing | If it fails |
|---|---|---|---|---|
| 1 | Privacy policy | Fill every form and list each field; list every third-party request in the network panel; compare both to the page | Every field, purpose, retention period, processor and a contact, with a last-updated date, linked from every footer | Write it from the two real lists; never ship a template naming another company or product |
| 2 | Terms of service | Check the terms against the product: paid plan, cancellation, liability, governing law; linked from signup and checkout | Terms describe what is actually sold and are reachable before payment | One plain-language page; a brochure site needs a short one, a store the full one |
| 3 | Refund policy | Buy in test mode, then look for the refund rule at checkout, in the confirmation email and on the policy page | Same window, same conditions, same contact in all three, and the platform's own settings match | Write the rule once, link it at checkout, align the platform settings |
| 4 | Cookie policy | DevTools > Application > Cookies per template; list name, party, purpose, expiry | Every cookie listed with purpose and duration; nothing non-essential before consent | Build the table from the real cookies, then delete the ones nothing needs |
| 5 | Cookie consent banner | Load in a clean profile: does anything non-essential load before a choice is made? | Nothing non-essential before acceptance; reject as easy as accept; choice remembered | Gate the tags in the tag manager or the app, not just behind a visual banner |

3. **Data and consent behaviour.**

| # | Item | The test | Passing | If it fails |
|---|---|---|---|---|
| 6 | Form consents | Submit each form unticked, then ticked; inspect what the server received | Submission refused, or the purpose simply not applied; consent stored with timestamp and wording version | Enforce on the server; a checkbox that exists only in the UI is not consent |
| 7 | Collect only needed data | List every field and name the decision it drives | Each field has a purpose; no ID number, birth date or phone the business does not use | Delete the field and the column behind it |
| 8 | Audit third-party SDKs | List every third-party script, iframe and pixel; for each, who receives what | Each has a purpose, appears in the notice, and sits behind consent if it tracks | Remove, self-host, or gate it |
| 17 | Age consent for minors | Could a minor use any flow: community, chat, uploads, store, newsletter? Is there an age step? | Where the product is not for under-18s, an age declaration blocks the flow and the rules are stated | Add the gate; on a business site the better fix is collecting no birth date at all |
| 20 | Data deletion option | Ask for deletion as a user would, then follow it through the database, storage, email list, analytics and backup note | A documented route, executed in the stated window, with evidence it ran | Add the route and a runbook line, including the storage cleanup and the email-list removal |

4. **Claims, patterns and money.**

| # | Item | The test | Passing | If it fails |
|---|---|---|---|---|
| 9 | Remove dark patterns | Walk every signup and checkout: least-committing default, cancel as easy as subscribe, no fake countdown, no pre-ticked upsell | Least-committing option is the default, cancel is one click, no fake urgency | Remove it; keep a before/after screenshot |
| 10 | No hidden fees | Compare the price at landing page, product page, cart, checkout and confirmation, with tax and shipping added | One total, or the extra named before the payment step | Show the breakdown at the cart |
| 11 | No fake reviews | Look for a review with no source, a stock-photo customer, a count with nothing behind it | Reviews are real, attributable and dated, or removed | Delete, or replace with verifiable proof such as a link to the business's own reviews |
| 12 | No unsupported claims | List every superlative and promise, then ask where the evidence is | Each has a source, a date or an honest qualifier | Cut or qualify; remove outcome promises in health, legal and finance |
| 16 | Business details | Try to find legal name, address, phone, email and registration details without a contact form | On the contact page and in the footer, matching the payment gateway's merchant record | Add them; a store's details must match the gateway or payouts get held |
| 18 | Unsubscribe link | Subscribe with a test address, open the email, click unsubscribe | One click, honoured immediately, confirmation shown | Use the email platform's own unsubscribe, never a hand-managed list |

5. **Accessibility, which is also legal exposure.**

| # | Item | The test | Passing | If it fails |
|---|---|---|---|---|
| 13 | Alt text | Inspect every image that carries meaning; decorative images should have an empty alt | Described in the page's language, not "image1.png" | Add it; charts describe the finding |
| 14 | Colour contrast | axe DevTools on each template, plus text over images, placeholders, disabled buttons, focus rings | 4.5:1 body, 3:1 large text and UI boundaries | Change the colour token, not the one instance |
| 15 | Keyboard navigation | Put the mouse away: tab through page, menu, modal, form, checkout; Escape closes overlays | Every action reachable, focus visible, no trap, logical order | Fix focus styles and the trap; see `accessibility/accessibility-audit` |

6. **Assets.**

| # | Item | The test | Passing | If it fails |
|---|---|---|---|---|
| 19 | License stock images | For every image, icon, font and video: source, licence, attribution, commercial use | A source-and-licence line per asset in the credits file, receipts kept for paid assets | Replace with a free-licence asset or buy the licence; "found on Google Images" is not a licence |

## If the site or its users are in Sri Lanka

Read from the Data Protection Authority's published FAQ (dpa.gov.lk/faqs, read 2026-12-29): Sections 2 and 3, Part I (Processing of Personal Data) and Part III (Controllers and Processors) come into operation on **1 January 2027**. It binds private organisations processing personal data, and organisations outside Sri Lanka offering goods or services to people there. Processing as part of a business or professional activity is in scope. Valid consent is freely given, informed, clear and affirmative; silence is not consent; consent is one of several lawful bases, so name the basis per purpose instead of relying on "by using this site you agree". Controllers also carry a Data Protection Management Programme duty (s.12), plus DPO, breach, DPIA and cross-border rules.

The practical floor for a small site: a notice at the point of collection; only the fields the business uses; a named retention rule; a working copy, correction and deletion route; written processor terms with each vendor; a one-page record of what is collected where; security proportional to the data; a breach route; consent as an unticked box per purpose; and nothing collected from under-18s without a guardian's consent.

## Outputs

- A PASS / FAIL / NOT APPLICABLE line per item, with the fix owner and the evidence used.
- The inventory: pages, forms, tags, emails, assets, vendors.
- The list of items that could not be checked and why.

## Acceptance checks

- Every item has a result, and "not applicable" carries a reason.
- Every FAIL has a named fix and an owner.
- The policy pages quote the site's real fields, vendors and retention, not a template's.
- The consent and deletion items were tested as a user, not read as code.

## Limitations

- Not legal advice, and not a substitute for a lawyer in a regulated sector.
- A checklist proves the listed checks ran; it does not prove compliance.
- Jurisdictions move: the Sri Lankan dates carry their read date and should be re-checked.
- Items 13-15 are the visible accessibility floor; a keyboard walk is not a screen-reader audit.

## Sources

- The 20-item list: TikTok checklists collected 2026-12-29 (creators: an unnamed account, baroobi | Cybersecurity | AI, and Lincoln Devine for the companion nine-item list). The lists are used as an index; every test, pass condition and fix here is original.
- Sri Lanka: Personal Data Protection Act, No. 9 of 2022 (as amended), and the Data Protection Authority FAQ, https://dpa.gov.lk/faqs (read 2026-12-29).
