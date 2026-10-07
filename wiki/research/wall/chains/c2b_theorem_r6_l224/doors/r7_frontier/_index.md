---
name: research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier
desc: |
  Open door, the area's live frontier: C2'b at r >= 7 -- open
  EXACTLY, the missing piece being a uniform-in-r mechanism, not
  any single further instance (the per-r procedure stays cheap).
  First data: the trailing-one injection rho' = 3 rho + 2^E,
  proved at every r; its minima preservation mu_-(r+1, E+1) =
  3 mu_-(r, E) + 2^E is observed at r = 4..6 only, unproved; the
  census grows by new top classes only, counts 2/4/5, boundedness
  unproved. Both outcomes of any run are wins.
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T22:36:08Z
---

# research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier

[[research/wall/chains/c2b_theorem_r6_l224/doors/_index|..]]

***

**Status: open.**

**The problem.** C2'b as posed — the mu-shift identity
mu_{-c}(r, E + 3^{r-1}) = mu_c(r, E) on all realized classes at
q = 3 — remains open exactly at r >= 7. Nothing at r >= 7 is checked
by this claim's evidence or by any other page of the area; the
theorem stops at r <= 6 because the executed objects stop there, not
because anything breaks.

**Shape of the residual.** The residual is precisely a uniformity
problem. The confinement theorems (L216) close bar-attaining and
non-very-high classes at EVERY r, uncapped, and every r <= 2 class
(L216's Theorem D2; at r = 1 no blocked chains exist, L213); so the
all-r residual is exactly the very-high non-bar classes. At each
fixed r those are finitely many (the very-high bound caps E at log2
of the executed V_max), and the finite
procedure of [[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] and
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] — exact V-table, strip
census, floor/spacing/peel closure, exact cascade on any survivor —
closes them. The per-r cost stays small: the table period is
2 3^{r-1}, and the executed maxima V_max(r) = 329 / 2011 / 8807 /
35957 at r = 3/4/5/6 grow by a factor of roughly 4-6 per r, so the
prefix caps grow by a couple of letters per r. What no finite stack
of instances supplies is the INFINITE union over r — a mechanism
uniform in r.

**First data: the trailing-one ladder.** Appending a trailing
1-letter is a realization injection (r, E, -1) -> (r + 1, E + 1, -1)
with the same v_0 and rho' = 3 rho + 2^E — proved at every r. On the
executed censuses every inherited very-high non-bar minimum satisfies
mu_-(r+1, E+1) = 3 mu_-(r, E) + 2^E EXACTLY, and the census grows by
new top classes only (counts 2/4/5 at r = 4/5/6). Missing, and
sufficient for a uniform mechanism if proved: (a) the ladder sends
minima to minima (not merely chains to chains), and (b) the count of
new top classes per r stays bounded (or their closures admit a
uniform argument). A proved uniform-in-r law for mu_-(r, E) would
also hand every value-reading consumer a certified floor at all r —
the collapse (L212) says that is the whole value-reading design
space.

**Both outcomes are wins.** The procedure is an honest dichotomy at
each r: either every window closes (the theorem extends), or a
candidate survives floor, spacing, and peel and is then decided by
the exact realization test at its (r, E + 3^{r-1}, +1) partner — and
a realized survivor is a certified C2'b counterexample, which would
resolve the question as posed. Neither answer is presumed.

**Caution on extrapolation.** The ladder data is executed at
r = 4..6 only. Small-r regularity is not evidence at depth:
elsewhere in the corpus a diagonal pattern certified through 21
consecutive rungs was refuted at the 22nd (L314). The door's value
rests on the proof targets (a) and (b) above, not on the per-r data
continuing.
