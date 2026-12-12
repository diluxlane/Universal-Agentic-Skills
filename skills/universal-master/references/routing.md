# Routing policy

Routing is deterministic first, contextual second.

1. **Trigger match.** Compare the normalized request against registry `triggers`. A trigger hit is a candidate, not a selection.
2. **Exclusion filter.** Drop any candidate whose `exclusions` match the request.
3. **Dependency expansion.** Add required dependencies, one level only.
4. **Environment filter.** Drop candidates whose `tools` are unavailable or whose `permission_class` exceeds what is granted.
5. **Ranking.** Order by expected effect on the deliverable, then by maturity (tested before untested), then by narrower scope.
6. **Cap.** Five skills maximum. If more are needed, the task should be split into phases.
7. **Record.** Keep the selected list with reasons and the rejected list with reasons in the run report.

A user-named skill bypasses ranking but not steps 2 and 4.

## Unknown tasks

When nothing matches, the answer is not "use everything". State the gap, name the nearest adjacent capability, and either run a generic safe workflow (normalize, research, draft, verify) or ask one question.
