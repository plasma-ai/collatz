---
name: theory/g0_cycles/L2006_constant_height_fiber_order
desc: "The exact integer height fiber of a positive swap loop, a fixed descent rank, and the prime-height obstruction to a fixed-sum repair."
tags: []
sources: []
id: L2006
statement: |
  For an ordinary positive integer forcing-one source of constant absolute
  half-height H>0 in L2005, presented with primitive odd period 2t,
  let u_i,v_i be its positive swap coordinates.
  They have one common reduced denominator delta, prime to six, dividing G.
  For any integer 0<=h<=H, the literal lift l_i(h)=2^h u_i+v_i and
  sigma_i(h)=2^(-h)u_i+v_i, with the same normal letters and reversal
  letters alpha_i plus or minus h, is integral at all phases if and only if
  2^h=2^H modulo delta. Such values are positive odd integers.
  If the original cycle is nontrivial, every integral lift is nontrivial.
  For h>0 its primitive odd period equals the original primitive period;
  for h=0 it is at most t. For h<H its maximum value is strictly below
  the original maximum, so (primitive odd period, maximum orbit value)
  decreases lexicographically. The denominators of z=u+v and w=u-v are
  delta_D=gcd(delta,2^H+1) and delta_M=gcd(delta,2^H-1), respectively.
  A globally least-period nontrivial source has delta_D>1, and every
  such integer source has delta_M>1. If H is an odd prime and delta_D>1,
  ord_delta_D(2)=ord_delta(2)=2H. In this prime-height case, any integer
  constant-height lift of the identical sum loop z at a nonnegative
  height h requires h=H modulo 2H, even if its twist is changed.
status: proved
tier: 0
depends_on: [L2005]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:35:09Z
---

# theory/g0_cycles/L2006_constant_height_fiber_order

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2006_constant_height_fiber_order/_proof|_proof]]: Literal inverse phases, primitive periods, an ordinary-integer rank, and a multiplicative-order obstruction.

***

**Dependency role.**
[[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_index|L2005 supplies the positive swap coordinates and their literal source equations]].
The [proof](_proof.md) identifies the exact integrality criterion and keeps
the rank comparison against the original orbit fixed.

**Standing.** Author-recorded, tier 0. This is a conditional descent and an
obstruction to its availability. It is not a proof that a lower height
exists. A smaller maximum alone does not contradict an arbitrary cycle of
globally least period.

## Roadmap

The stated criterion and order obstruction are proved at author standing.
The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|residual sketch]]
needs a change of the sum loop preserving forcing-one integrality, or an
independent exclusion of full-order sum denominators.
