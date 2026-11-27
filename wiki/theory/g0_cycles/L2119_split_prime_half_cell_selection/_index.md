---
name: theory/g0_cycles/L2119_split_prime_half_cell_selection
desc: "Exact split-prime unit-forcing cycles refute half-cell selection over an imaginary quadratic Euclidean ring, without refuting the ordinary integer selector."
tags: []
sources: []
id: L2119
statement: |
  Let O=Z[pi], pi^2=pi-2, and q be either 1+pi or -(1+pi).
  For the accelerated map T(x)=(qx+1)/pi^v, with v the exact pi-adic
  valuation, suppose a cycle of pi-units in O has least period 2t,
  exponent total 2a, nonconstant absolute half-height, and coprime
  norms of D=pi^a-q^t and M=pi^a+q^t. Its normalized S,U coordinates
  are those of this same source orbit. The proposed implication is
  that some positive exponent word v of length t and total a has
  rho_q(v) divisible by D in O, and hence supplies an integral half
  cycle. This assertion is over O rather than over ordinary integers.
  No order or positivity of elements of O is assumed.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T20:10:38Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2119_split_prime_half_cell_selection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2119_split_prime_half_cell_selection/_refutation|_refutation]]: Exact source orbits and complete norm-bounded exclusions of the split-prime half cells.

[[theory/g0_cycles/L2119_split_prime_half_cell_selection/evidence/_index|evidence/]]: Integer arithmetic checks of five split-prime sources, complete norm-bounded cycle censuses and all small half words.

***

The [refutation](_refutation.md) gives five exact sources and complete
exclusions of their respective half cells. The smallest has totals
(26,52); sources for both signs of q have totals (752,1504) and actual
zero-height cuts. They retain literal forcing one, full integral source
coordinates, exact prime valuations and inverse congruences in O.

**Standing.** Author-recorded computational refutation, tier 0. The
statement changes the ambient ring and scalar multiplier. It is not the
ordinary positive integer selector. In particular the model has no real
order, uses a=2t, and q is a unit times the square of the conjugate prime.
No assertion that every algebraic correction fails follows.

The [evidence](evidence/_index.md) proves completeness using integer norm
bounds and a finite lattice enumeration. It also enumerates every
positive (13,26) word independently of the orbit census. The normalized
identities are tested directly, with their forcing signs retained.

## Roadmap

This ring-uniform implication is refuted. The
[[research/g0_cycles/coupled_height_excursions/half_cell_occupancy|ordinary half-cell problem]]
remains open. The ordered model in
[[theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/_index|L2120]]
tests a different enlargement; its hypotheses must not be pooled with
this model's Euclidean-ring and unit-group properties.
