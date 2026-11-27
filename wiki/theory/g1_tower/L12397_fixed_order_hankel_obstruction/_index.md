---
name: theory/g1_tower/L12397_fixed_order_hankel_obstruction
desc: A formal H1 clock defeats every fixed determinant order after complete content division.
tags: []
sources: []
id: L12397
statement: |
  The single formal word product_(i>=1) O^(4i+8) E (O E)^i has depths
  tending to infinity at all sufficiently late present-dominated times.
  Its normalized deep-start states satisfy z_(i+1)=a_i z_i+b_i with
  a_i=3^(5i+8)/2^(6i+13), b_i=(2-(3/2)(3/4)^i)/2^(4i+12),
  and a_(i+1)/a_i=q=243/64. For each fixed h>=2 form the normalized
  Hankel matrix M_(r,s)=z_(j+r+s)/q^binom(r+s,2), 0<=r,s<h, and
  T_j=3^(5D_h)det M with D_h=h(h-1)(4h-5)/6. This is affine in
  the original C, nonzero at the formal point, and has valuation
  3h(h-1)(h-2) before dyadic clearing. For every fixed h, after
  complete image gcd division, its primitive affine margin is at most
  -(log2 q)j(j-1)/2+O_h(j) whenever its linear coefficient is nonzero;
  a constant form has no positive margin. Hence no fixed h supplies
  unbounded paid gain on this word. The assertion does not cover h=h(j),
  other complete contacts, or any fixed positive integer counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T01:53:59Z
---

# theory/g1_tower/L12397_fixed_order_hankel_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12397_fixed_order_hankel_obstruction/_proof|_proof]]: A formal H1 clock defeats every fixed determinant order after complete content division.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes exactly the card's scope. No independent whole-statement review
or Lean proof is claimed; L527 remains open.

**How to verify.** Read the argument and run
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/evidence/_index|the complete exact evidence entry point]],
whose finite checks and asymptotic limitations are stated separately.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/_index|The full-class research sketch]]
places this result beside the unresolved arbitrary-H1 price estimate.

## Roadmap

The stated result is established at author scope.
[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399
excludes this same formal source through a different, polynomial
construction with degree and complete content paid]]. The all-h affine
obstruction, whole H1 supplier and useful increasing-excess estimate
remain open.
