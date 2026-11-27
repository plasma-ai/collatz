---
name: theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction
desc: >-
  L2184: every fixed finite family of integer linear core tests on the
  least ranks misses primitive positive rational unit cycles; a pair
  outside those ranks detects the constructed cycles.
tags: []
sources: []
id: L2184
statement: >-
  For every R>=1 and finite C contained in Z^R, there are primitive
  positive rational cycles of 3y+1=2^e y_next, with all values above one,
  arbitrarily large minimum, and common odd denominator coprime to three,
  such that every form sum c_j y_j on their R least ranked values, for
  c in C, is either zero or has two-prime core at least one. Here the
  core of nonzero rational x is abs(x)/[2^v_2(x) 3^v_3(x)]. Each cycle
  in a sufficiently late part of the constructed family has a pair
  difference outside the selected prefix whose core is below one, and
  is therefore nonintegral. In particular no fixed rank bound and fixed
  coefficient bound supplies a uniform such certificate for all positive
  rational unit cycles above one. A retained irregular 306-state comparison
  additionally passes every pair test at arbitrary ranks and every
  four-value test on its six least values, but fails a specified four-value
  test on its twelve least values.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T00:03:24Z
---

# theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/_proof|_proof]]: Six exponent runs separate fixed low-rank arithmetic from an explicit adaptive pair certificate, including constant and zero linear forms.

[[theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/evidence/_index|evidence/]]: Exact finite instances of fixed-prefix failure, constant and zero forms, the outside-prefix pair repair, and the literal integer controls.

***

The [proof](_proof.md) uses six runs of exponents one and two. Fixed
runs on either side of the minimum fix the two-adic and three-adic
valuations of finitely many forms. A near-critical total makes the
minimum tend to infinity. Every nonconstant form then has growing core;
constant forms are integers. A long run farther up the ordered set
supplies a rejecting pair and tests the adaptive repair.

**Standing.** Complete author-recorded proof, tier 0. The all-rank-bound
statement is noncomputational and uses only elementary density of an
irrational rotation, proved in the argument. No independent review or
formalization is claimed. The [exact evidence](evidence/_index.md)
checks literal finite instances, all four-value tests on six and eight
least ranks, all 2624 nonzero coefficient vectors of norm at most twelve
on a three-rank instance, the constant and zero alternatives, and the
integer controls.

**Scope.** This settles the fixed-prefix repair in the
[[research/g0_cycles/shared_integer_values/certificate_limits|shared-value
argument]]. It strengthens the finite prefix obstruction in
[[theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/_index|L2183]].
It does not refute selection from arbitrary ranks, coefficients growing
with the input, additional constraints that eliminate these rational
families first, or a supplier restricted to hypothetical ordinary integer
cycles. It excludes no integer cycle and does not prove L526.

## Roadmap

For the constructed family, adaptive selection succeeds by using an
explicit pair outside the inspected ranks. A uniform adaptive supplier
for every primitive positive unit cycle remains open. A bounded-rank
replacement is unavailable; this theorem does not impose a growth rate
on a successful adaptive search.
