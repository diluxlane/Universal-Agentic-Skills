# Worked example — finding-and-vetting-skills

## The request

"Is there a skill for checking React performance before I ship?"

## What was done

1. Leaderboard checked for React-related packages; two candidates appeared with high install counts from a known organisation.
2. Keyword search for "react performance" and, separately, "bundle size" and "render profiling", because the first term alone missed a profiling-focused package.
3. Candidates vetted: install counts in the hundreds of thousands, official source, repository active within weeks, licence declared, and the skill text read end to end. One candidate turned out to be a checklist with no procedure, so it was not recommended.
4. Recommendation given with the facts and the exact command, and no install performed.

## What was said

> "react-best-practices" gives React and Next.js performance guidance from the official Vercel skills collection (185K installs, MIT).
> Install: `npx skills add vercel-labs/agent-skills --skill react-best-practices`
> More: the project's repository page.
> It is a rules pack, not a profiler: it will not measure anything. If you want measurement, the profiler route is a separate step.

## What was not said

No claim that the skill was audited, and no install. The person chose to install it the next day, at which point the install was recorded with its source and date.

## A rejection, briefly

A second candidate had 40 installs, no licence, and a description promising to "fix performance automatically". Rejected on all three, and the rejection was stated in one line rather than softened.
