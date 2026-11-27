---
name: theory/g0_cycles/L10346_sparse_pair_selector_classes
desc: Subunit pair certificates for bounded descents and sparse comparisons with large displacement gcd.
tags: []
sources: []
id: L10346
statement: Let e be a primitive positive exponent word of length K>=2 with D=2^E-3^K>0 and literal-unit rational vertices
  y_i=N_i/D>1. If either at most three exponents are at least two, or two distinct rotations differ at at most three proper
  prefix cuts and their displacement h has gcd(K,h)>3, then some distinct vertices satisfy 0<core_6(y_i-y_j)<1. Here core_6(x)=abs(x)/(2^nu_2(x)*3^nu_3(x)).
  More generally, any nonconstant cyclic concatenation of blocks of common length d>=2, identical except for one adjacent positive
  exponent pair (a_j,S-a_j), with common total E_0 and 2^E_0>3^d, has a subunit pair between block-boundary vertices. The
  proof consumes the effective measure in L328.
status: proved
tier: 0
depends_on:
- L328
created: '2026-10-29T23:48:52Z'
updated: 2026-10-30T00:39:06Z
---

# theory/g0_cycles/L10346_sparse_pair_selector_classes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10346_sparse_pair_selector_classes/_proof|_proof]]: Subunit pair certificates for bounded descents and sparse comparisons with large displacement gcd.

***

**Standing.** Author-recorded proof, tier 0. The published effective measure is consumed through L328 with its stated source qualification; there is no independent whole-statement review.

The [_proof](_proof.md) separates the height reduction, complete finite remainder, common-block rescaling and displacement-gcd classification. [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/evidence/_index|Exact evidence]] reconstructs the finite cases and controls.

## Roadmap

These are two unbounded classes of [[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|the open pair selector]]. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/_index|remaining small-gcd multi-descent domain]] still needs a uniform certificate, and flat integer cycles have not been placed in the selector's domain.
