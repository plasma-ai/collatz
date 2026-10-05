---
name: research/wall/wallb/value_law/mu_equality_locus_l243/doors/slack_threshold_law
desc: |
  The exact equality criterion as a slack law: EQ(r, E) iff the
  cell's slack is below the strip width w_c(r), with the measured
  widths r + 5 (c = -1, widening linearly) against 6, 3, 2, 1, 1
  (c = +1, collapsing to 1 by r = 4). Open: the criterion is a
  recorded target, not a theorem.
tags: []
sources: []
status: open
created: 2026-07-23T23:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/wallb/value_law/mu_equality_locus_l243/doors/slack_threshold_law

[[research/wall/wallb/value_law/mu_equality_locus_l243/doors/_index|..]]

***

The opposite count trends in the claim's data -- equality counts
rising 3, 5, 6, 7, 8 at c = -1 and falling 3, 3, 2, 1, 1 at c = +1
-- are the window shadow of a slack-strip structure: at each rank r
the realized E-strip has a first-realized and a first-failing E, and
the measured equality strip width w_c(r) = E_firstfail -
E_firstrealized reads 6, 7, 8, 9, 10 (= r + 5) at c = -1, widening
linearly, against 6, 3, 2, 1, 1 at c = +1, collapsing to width 1 by
r = 4 -- reproduced exactly from independent censuses on both sides
of the sign. Tails are constant-FALSE at both signs in-window: the
sign content lives in the width law, not in the tail value.

The door's target is the criterion

    EQ(r, E)  iff  slack(r, E) < w_c(r),

turning EQ-CHAR's per-cell table comparison into a one-inequality
law, with the two faces staked separately: the c = +1 collapse
(width reaching and holding 1) and the c = -1 linear widening. Two
structural inputs bound the search. First, EQ-CHAR already reduces
the criterion to anchored-census comparisons, so a slack law is
equivalent to a uniform statement about how the loop-free branch's
minimum tracks the ladder branch across an E-strip. Second, any
periodicity input must be read at the comparison modulus D_{r+1} =
ord_{q^{r+1}}(2) -- the claim's honest-negative probe shows bare
E-periodicity at the naive period fails in-window, and eventual
V-table periodicity makes the criterion a FINITE check per rank
once cited past the pre-periodic strip. The slack frontier at
higher rank is charted in the wall's census lane (L262); rank
r >= 7 is unexplored terrain for this door as for the claim.
