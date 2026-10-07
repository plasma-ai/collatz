---
name: research/g2_divergence/b1/bad_set_structure_l9/routes/annealed_kesten_tree_bound
desc: |
  Dead route: the two-type annealed predecessor walk has Kesten
  exponent one, hence only an x/m Green scale. That coefficient is
  not summable from density zero, the annealed model is exactly
  twin-blind, an almost-everywhere quenched theorem misses the
  exceptional arithmetic root set, and killed paths omit order-one
  excursion populations.
tags: []
sources: []
status: dead
created: 2026-07-26T09:23:52Z
updated: 2026-10-07T20:47:24Z
---

# research/g2_divergence/b1/bad_set_structure_l9/routes/annealed_kesten_tree_bound

[[research/g2_divergence/b1/bad_set_structure_l9/routes/_index|..]]

[[research/g2_divergence/b1/bad_set_structure_l9/routes/annealed_kesten_tree_bound/evidence/_index|evidence/]]: Machine evidence for the dead annealed route: the exact Kesten
matrix normalization, exact rational killed-population sums at
two decades of scale, the twin-blindness and non-summability
obstruction checks, and the exhaustive within-window vs full
membership census at the calibration roots.

***

**Status: dead** (obstruction and reopening condition below).

The proposal: bound alien predecessor trees by a killed branching
walk at the Kesten-critical normalization, then de-anneal. Pass to
the coefficient-level surrogate that replaces the affine child
(n - s)/3 by its multiplicative displacement n/3 (s = +1 the Collatz
sign, s = -1 the twin), Haar-average the mod-3 predecessor gate
while retaining parity type, and the weighted offspring matrix is
M_kappa = ((0, 2^-kappa), (3^(kappa-1), 2^-kappa)). At kappa = 1
this is ((0, 1/2), (1, 1/2)) with characteristic polynomial
(lambda - 1)(lambda + 1/2): the lower unit-root normalization,
predicting a killed within-window count of order x/m. (The family
has a second unit root at kappa = 2, whose quadratic scaling cannot
give the door's linear-in-x inequality.) Exact rational evaluation
of the surrogate's killed population, truncated at 800 generations
with the remaining generation mass reported, gives the linear scale,
with constants near 2.27 x/m at root 5 and 2.59 x/m at root 17, flat
across two decades of x (evidence/main.py; exit 0 asserts the gate
rates, the matrix algebra and a classification with no unresolved
trajectory, while these constants and the excursion share below are
reported in its output, not asserted).

**Why it cannot close the door.**
[[research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|The
tree-bound door]] asks for #(PredTree(m) cap [1, x]) <= h(m) x with
x_0 uniform over the candidate roots, h summable with sum below one,
and tail control. Three failures, each prior to the route's own
named annealed-to-quenched gap.

1. **Twin blindness.** M_kappa contains no sign: the surrogate
   discards the affine displacement, and the gate residues 4 mod 6
   for +1 and 2 mod 6 for -1 have the same marginal rate 1/6. The
   door records that a sign-blind smallness certificate is refuted
   outright by the inhabited alien trees of 3n - 1.
2. **Non-summability.** Criticality supplies h(m) of order 1/m, and
   natural density zero does not imply sum over S_V of 1/m
   converges: the set union_k [2^(k^2), 2^(k^2) + floor(2^(k^2)/k)]
   has density zero with divergent harmonic sum. This is a logical
   gap, not a missing estimate.
3. **Quenched and excursion gaps.** An almost-everywhere theorem
   over a Haar 3-adic environment says nothing about the arithmetic
   set S_V of [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]](d),
   which may sit inside the exceptional null set; and killed paths
   omit excursions above x. Exhaustive orbit classification for
   every n <= 200000 puts the omitted population near sixty percent
   on both signs at the calibration roots 5 and 17 -- controls, not
   asserted members of S_V.

**Reopening condition.** A sign-sensitive quenched or capacity
estimate valid for every m in S_V, with decay summable on that root
set (strictly stronger than the critical 1/m), together with a
separate +1-specific excursion bound. A smaller annealed constant is
not a reopening.
