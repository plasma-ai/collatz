---
name: research/g0_cycles/q7_ladder_anatomy_l136/doors/floor_growth
desc: |
  Door (dormant): escape (N1) -- grow the verification floor X_0
  with m. Works in principle, and Part F' gives its exact cost: the
  certified Rhin-chain requirement is X_0(m) = delta^(m/176.89)
  -scale, and the exact stall runs show the true need is
  delta^m-scale, i.e. verification cost 2^(0.66 m) per unit of
  frontier. Not walled -- nothing forbids it -- but uneconomic as a
  route to "all m": the cost law is the content.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:50:00Z
updated: 2026-10-07T22:29:09Z
---

# research/g0_cycles/q7_ladder_anatomy_l136/doors/floor_growth

[[research/g0_cycles/q7_ladder_anatomy_l136/doors/_index|..]]

***

**Status: dormant.**

**The approach.** Escape (N1) of
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 Part E's fixed-floor
no-go]]: raise the verification floor X_0 as a function of m. The
witness theorem is
anchored at the published floor, X_0 = 695 * 2^60 as L136's
Conventions read it: that value is
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]]'s
attribution to the journal version, while the held arXiv v3 of
Hercher's paper prints 704 * 2^60. A floor growing fast enough in m
evicts the witnesses (their Lambda no longer fits under the shrunken
Cor-5 and B1 thresholds), and the per-m family F regains traction at
that m.

**The cost.**
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 Part F' certifies the
floor-growth cost]] exactly: excluding m within F demands
X_0(m) > (73/(162 ln 2))
(T_flip(m)/C^14.3)^(1/176.89), i.e. delta^(m/176.89 (1+o(1))) with
effective constants -- already exponential in m from the Rhin
exponent chain alone. The exact stall runs of Part F show the
certified exponent understates the need: the mechanism's true reach
scales like X_0 itself against a flip threshold of delta^m-scale, so the
honest cost of frontier is verification work ~ delta^m = 2^(0.66 m)
per unit m -- matching the actual published record (m = 91 at
X_0 ~ 2^69.4). Every known verification-floor technology pays that
cost in computation.

**Why dormant, not walled.** No theorem forbids floor growth; the
door carries a cost law, not a wall. It remains the correct account of
what finite computation yields (a floor raise moves the stall boundary
by continued-fraction cells of delta; at the published floor it sits
one cell from the wall) and would become live
if the per-unit cost dropped below exponential -- which no method in
the family offers. As a route to all m it is a non-starter by the
cost law; as a route to any FIXED further frontier it works and is
merely expensive.

**What survives.** The named inequality itself: any future claim of
a per-m exclusion at floor X should be checked against
X > delta^(m/176.89) first -- a one-line sanity gate the F' law
supplies with certified constants.
