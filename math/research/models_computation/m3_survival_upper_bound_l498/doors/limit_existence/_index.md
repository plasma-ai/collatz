---
name: research/models_computation/m3_survival_upper_bound_l498/doors/limit_existence
desc: |
  Dormant door: prove that lim N3(k)^(1/k) exists. The counts are
  iterates of a two-matrix cocycle driven by an aperiodic Sturmian
  word, so the growth is a Lyapunov-type quantity, not a Perron
  root; the natural route is unique ergodicity of the irrational
  rotation plus subadditive/multiplicative ergodic machinery, with
  the failure points recorded here.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/m3_survival_upper_bound_l498/doors/limit_existence

[[research/models_computation/m3_survival_upper_bound_l498/doors/_index|..]]

***

**Dormant.** The claim deliberately asserts inequalities
only; with
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]] (the
m3 survival growth floor) the rate is pinned
to [19/10, r3], but no statement that
lim N3(k)^(1/k) exists is filed anywhere in this cluster.

**Why existence is not free.** N3(k) is the total mass of
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|the L47
cocycle]] driven by the Sturmian word of slope log_3 2 -- aperiodic
because 2^a = 3^b is impossible (unique factorization). There is no
single finite matrix whose Perron root is the rate, so
Perron-Frobenius gives nothing directly, and naive
submultiplicativity of the counts across concatenation fails
because the driving word is not shift-invariant: the window
occurring at level j depends on j.

**The natural route.** The rotation by log_3 2 is uniquely ergodic;
the cocycle is a fixed pair of nonnegative matrices read off a
two-cell partition. Kingman/Furstenberg-Kesten machinery yields an
almost-everywhere Lyapunov exponent, and unique ergodicity plus a
continuity or uniformity argument would upgrade it to convergence
along the one orbit that matters here. The known failure point:
the standard uniform-convergence theorems for subadditive cocycles
over uniquely ergodic systems require continuity of the cocycle at
the partition boundary, which fails for discontinuous
(cell-indicator) cocycles in general; Sturmian-specific arguments
(bounded discrepancy, three-distance) are the plausible patch. No
part of this is filed; anyone opening this door should also say
what the limit is being compared to (the periodic approximants of
this cluster carry exact algebraic data but no proved comparison).

**Value.** Existence would turn the pair's window into a statement
about one number and make the periodic-approximant proximity data
meaningful as approximation rather than coincidence.
