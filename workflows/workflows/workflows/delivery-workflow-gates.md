# Workflow — Delivery gates (change → preview → approval → production)

**Skills:** release-readiness, responsive-qa, source-of-truth-discipline, change-verification

## Why this exists

A live site that is edited directly stops matching its repository. From that moment every later deploy
publishes an older site than the one people are using, and nobody can tell which state is real. This
workflow makes the repository the only source of truth and makes the owner's approval a recorded step
instead of an assumption.

## Steps

1. **Read the current state before changing anything.** Open the repository and the live site and
   compare them. If they differ, bring the repository to match the live site first, as its own change.
   Never start new work on a drifted pair.
2. **Change in the repository.** One branch, one purpose. Commit the change with a message that says
   what changed and why.
3. **Build a preview.** Let the host build the branch. The preview is the only thing the owner
   reviews; production is not touched yet.
4. **Verify the preview yourself first.** Run the QA gates below on the preview URL, at every width,
   before asking anyone to look at it.
5. **Ask for review with the preview link and a one-line summary** of what changed. One deliverable at
   a time, in the order agreed, not a batch.
6. **Record the approval in words.** A typed approval is approval. A reaction, a silence or an
   unanswered preview is not. If the answer is a question, answer it and ask again plainly.
7. **Promote the same commit to production.** Production is deployed from the reviewed commit, never
   re-edited by hand. If the deploy needs a manual step, it happens once, on that commit.
8. **Verify production after the deploy.** Load the live URL, confirm the change is present and the
   rest of the site is intact, and confirm the deployed commit matches the reviewed one.
9. **Write the record.** What changed, the commit, the preview link, the approval, the live check.
   Anything not verified is stated as unverified.

## Quality gates

- Repository and live site match before work starts and after it ships.
- No direct edit to a live site, ever, including "small" fixes.
- Preview verified by the builder before it reaches the owner.
- Viewport matrix at 320, 360, 375, 390, 412, 430, 768, 1024, 1470 and 1920; home plus three inner pages.
- Full scroll, every control, every animation; cut text, overlap, off-screen elements and side or
  bottom gaps all checked.
- Media compressed per device; text sharp in every frame.
- Side-by-side comparison with the original design where one exists.
- No dead links, no unasked numbers, metadata and share image present.
- The owner's approval exists in words, and the production deploy is traceable to the reviewed commit.
- One push per repository, batched after the work is done, so deploy quotas are not burned by
  intermediate commits.

## Failure modes this prevents

- **Live-site edit:** production changes with no commit behind it; the next deploy silently reverts it.
- **Preview-less approval:** the owner approves a description rather than the thing.
- **Reaction-as-approval:** a thumbs-up on a list is read as a yes to every line.
- **Deploy drift:** the reviewed commit is not the deployed commit, so the approval covers something
  else.
- **Quota burn:** many small deploys use up a free plan's daily and monthly allowance mid-work.

## Final report

State VERIFIED, PARTIAL or BLOCKED with evidence: the commit, the preview link, the approval, the live
check. A deploy that has not been checked on the live URL is PARTIAL, never VERIFIED.
