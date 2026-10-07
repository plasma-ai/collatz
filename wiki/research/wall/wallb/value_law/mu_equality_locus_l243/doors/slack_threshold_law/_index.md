---
name: research/wall/wallb/value_law/mu_equality_locus_l243/doors/slack_threshold_law
desc: |
  The exact equality criterion as a slack law: EQ(r, E) iff the
  cell's slack is below a frontier slack. L262 proves this as an
  exact IFF at r <= 7, both signs, and refutes the staked width
  profiles (r + 5 at c = -1; collapse to 1 at c = +1) as window
  shadows. Open: the asymptotic fate of the frontier slack.
tags: []
sources: []
status: open
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T21:15:07Z
---

# research/wall/wallb/value_law/mu_equality_locus_l243/doors/slack_threshold_law

[[research/wall/wallb/value_law/mu_equality_locus_l243/doors/_index|..]]

***

The opposite count trends in the claim's data -- equality counts
rising 3, 5, 6, 7, 8 at c = -1 and falling 3, 3, 2, 1, 1 at c = +1
-- are the window shadow of a slack-strip structure: at each rank r
the realized E-strip has a first-realized and a first-failing E.
On the r <= 5 window the measured first-inequality slacks read
6, 7, 8, 9, 10 at c = -1 and 6, 3, 2, 1, 1 at c = +1, which suggested
a linear widening r + 5 on the minus side and a collapse to 1 on the
plus side. Both profiles are false as laws:
[[theory/wall/wallk/L262_slack_frontier_law/_index|L262]] extends the
census to r = 7 and finds 11, 11 at c = -1 (r = 6, 7; the widening
stalls) and 2, 2 at c = +1 (the floor rises again).

The door's target was the criterion

    EQ(r, E)  iff  slack(r, E) < w_c(r),

turning EQ-CHAR's per-cell table comparison into a one-inequality
law. L262 (proved, tier 0) settles it in-window in a different form:
on ladder-defined cells, equality holds iff sigma < sigma_fail(r),
with sigma_fail(r) = min_u[e_u + B_u(r)] - s(r + 1) the cheapest
beater entry through a non-leaf anchor preimage u, the minimum
restricted to entries landing on ladder-defined cells, at every
r <= 7 and both signs (the restriction binds: at c = +1, r = 1 the
unrestricted entry min 5 = e_5 + B_5(1) lands on a parity-undefined
cell, and the defined frontier is 10 via u = 85). The threshold is
not a monotone per-sign schedule; sign enters only through the rung
price s = v_2(3 + c) and the beater spines. What stays open is the fate of
sigma_fail(r) beyond r = 7, which reduces to the growth of the
cheapest INTO-u spines (L262's named residual). Any periodicity
input must be read at the comparison modulus D_{r+1} =
ord_{q^{r+1}}(2) -- the claim's honest-negative probe shows bare
E-periodicity at the naive period fails in-window.
