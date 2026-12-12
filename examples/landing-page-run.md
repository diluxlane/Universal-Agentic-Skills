# Worked example — landing page for a small bakery

Synthetic scenario. No real client.

**Request.** "We need a one-page site for a bakery in Colombo. Warm, not corporate. One button: order on WhatsApp."

**Contract.**
- Deliverables: one page, responsive, with a menu section, opening hours and a single call to action.
- Out of scope: online payment, ordering system, blog.
- Done: renders at 320/375/768/1024/1440 with real menu text; keyboard navigable; contrast passes AA; page under 500KB of images.

**Skills selected.** reference-informed-design (no reference given, so skipped), visual-hierarchy-and-type, animation-toolkit, responsive-qa, accessibility-audit, release-readiness.

**What happened.**
1. Type scale 1.25 from 16px; one serif for headings, one sans for body.
2. Menu built from the real list, longest item name tested at 320px.
3. Motion: 220ms fade-up on section entry, disabled under `prefers-reduced-motion`.
4. QA found horizontal scroll at 320px caused by a fixed-width price column; fixed with a two-line layout.
5. Contrast check: the muted grey failed AA at 4.1:1 and was darkened to 4.8:1.

**Result.** VERIFIED, with the QA log and the contrast output attached. The client was told the WhatsApp link is a placeholder until they supply the number.
