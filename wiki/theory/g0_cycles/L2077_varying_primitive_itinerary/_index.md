---
name: theory/g0_cycles/L2077_varying_primitive_itinerary
desc: "A fixed difference denominator seven admits positive rational coupled words with unbounded primitive exponent length."
tags: []
sources: []
id: L2077
statement: |
  For every n>=0 let f_n=(2,1,(1,3)^n,1,3,3) and put its only
  reversal at index 2n+3, with zero-based indexing. Its primitive
  exponent length is 5+2n. The cyclic signed numerator sequence is
  (1,-1,(-5,-11)^n,-5,-11,5) over reduced denominator d=7.
  Its unsigned fixed point has reduced denominator
  q_n=D_n=1024*16^n-243*9^n and numerator
  rho_n=(2816*16^n+243*9^n)/7.
  Thus no bound depending on d alone bounds the primitive exponent
  length of all such positive rational coupled words.
  These are not unit sources: at either eligible height H=1 or H=2,
  q_n>2^H+1. The height H=3 satisfies d|2^H-1 but its reversal
  letter three is then ineligible.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:23:44Z
---

# theory/g0_cycles/L2077_varying_primitive_itinerary

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2077_varying_primitive_itinerary/_proof|_proof]]: Proof of L2077: A fixed difference denominator seven admits positive rational coupled words with unbounded primitive exponent length.

***

The [proof](_proof.md) supplies the stated result.

**Verification.** Author-recorded, tier 0. No independent review or
formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/_index|exact evidence]]
regenerates the named examples and checks the finite consequences;
it does not certify the infinite theorem by enumeration.

## Roadmap

The family proves the limitation of a difference-conductor-only
extension of
[[theory/g0_cycles/L2076_projective_odd_period_rigidity/_index|the fixed-itinerary period theorem]].
A uniform repair would have to use both height divisibilities and
reversal eligibility together, as the
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/_index|remaining sketch]]
requires.
