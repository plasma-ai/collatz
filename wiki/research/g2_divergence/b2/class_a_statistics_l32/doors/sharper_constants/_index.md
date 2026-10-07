---
name: research/g2_divergence/b2/class_a_statistics_l32/doors/sharper_constants
desc: |
  Dormant door: sharpen the shipped constants -- push the stopping
  rate exp(-k/200) toward the true binomial rate D(11/20 || 1/2) ~
  0.0050084, take gamma closer to 1/2 to lower the dip exponent
  theta = 0.97 (toward ~0.896 under Ax3's depth cap, short of the
  Korec exponent log 3 / log 4 ~ 0.7924), and quantify the axiom
  constants' entry into the thresholds. Nothing blocks it; no
  consumer needs it -- the claim's content is axiomatic sufficiency,
  not constants.
tags: []
sources: []
status: dormant
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T20:48:14Z
---

# research/g2_divergence/b2/class_a_statistics_l32/doors/sharper_constants

[[research/g2_divergence/b2/class_a_statistics_l32/doors/_index|..]]

***

**Status: dormant** (nothing wrong; nobody has pushed).

**The program.** Three independent sharpenings are visible from the
proof, none attempted:

- **Rate.** Fact 2's exponential-moment bound at t = 1/10 gives
  exp(-k/200); optimizing t (or applying the exact binomial tail)
  gives the Chernoff rate D(11/20 || 1/2) = 0.0050084..., a ~0.2%
  improvement in the exponent constant per unit gamma-gap, and the
  exact-integer certification method in L32's `evidence/main.py`
  extends to any rational sub-rate.
- **Exponent.** gamma = 11/20 is one fixed choice; any
  gamma in (1/2, 1 / log2 3) makes lambda = 3^gamma / 2 < 1 and the
  same two-pass counting run. As gamma -> 1/2 the admissible dip
  exponent theta falls, at the price of a vanishing rate constant
  and growing thresholds, but Ax3's depth cap k <= (1/2) log2 N
  bounds this argument: at the cap a light itinerary multiplies
  sizes near N by lambda^k = N^((1/2) log2 lambda) at best, so theta
  stays above 1 - (1/2)(1 - (1/2) log2 3) ~ 0.896 this way (a hand
  estimate). The Korec exponent log 3 / log 4 ~ 0.7924 for genuine T
  uses itineraries of depth ~ log2 N, which Ax3 does not control;
  whether class generality reaches below ~0.896 at all is unmapped.
- **Thresholds.** N1 = 2^73 and the N2(C1) condition are generous;
  both come from single displays and shrink with sharper splits than
  the (1/2, 1/2) budget used in part (ii).

**Why dormant.** For genuine T the classical theorems are already
stronger than anything this program would yield, and no in-class
consumer is rate-sensitive: the area's no-go reading (statistics
cannot decide the bad set) needs only SOME positive rate. Push here
only if a consumer appears that trades on the constants -- e.g. a
quantitative interlock where the class-A rate must beat a specific
witness budget.
