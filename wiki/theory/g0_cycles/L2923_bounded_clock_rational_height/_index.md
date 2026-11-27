---
name: theory/g0_cycles/L2923_bounded_clock_rational_height
desc: "Closed positive rational cycles can have bounded descent clocks and arbitrarily small total reset while their height grows exponentially in period."
tags: []
sources: []
id: L2923
statement: |
  For every B>=33 and epsilon>0 there is a finite C and infinitely
  many primitive positive rational unit-forcing 3x+1 cycles with
  odd-unit phases and positive integers r,t, exponent word
  (1,2)^r 2^t, length K=2r+t and
  sum A=3r+2t, whose minimum m and maximum M satisfy
  B<m<C, 0<A log2-K log3<epsilon, and
  M/m>(9/8)^(K/3). At every descent state the clocks
  q=v2(v-1), s=v2((v-1)/2^q+1), v=3(x+1)/2, have
  q=1, s in {1,2}, and ((v-1)/2^q+1)/2^s>=1.
  The product of all raw reset ratios (v+2^q-1)/v is 2^A/3^K.
  These cycles are nonordinary. Thus these rational closure, clock,
  minimum and total-reset hypotheses imply no polynomial height
  bound in K and m. All logarithms are natural.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:16:03Z
---

# theory/g0_cycles/L2923_bounded_clock_rational_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2923_bounded_clock_rational_height/_proof|_proof]]: An irrational-rotation choice of two run counts gives closed rational cycles with tiny reset, bounded clocks and exponential height.

[[theory/g0_cycles/L2923_bounded_clock_rational_height/evidence/_index|evidence/]]: Exact closed rational phases, bounded clocks, reset products and ordinary-run controls for the height family.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary and includes the infinite-family argument. Exact finite
controls recompute every phase, clock and reset product. No logarithm
measure or external theorem is needed.

Here a rational odd unit has odd numerator and odd denominator in
lowest terms; valuations are rational two-adic valuations. Such a
cycle is not a cycle of positive ordinary integers. The actual
integer endpoint differences required by
[[theory/g0_cycles/L2917_local_maximum_carry_graph/_index|the complete
context-spacing consumer]] are absent.

The [[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|whole-cycle
height attempt]] records the precise failed implication and the
ordinary divisibility repair. The claim does not rule out a height
bound that uses ordinary integrality essentially.

## Roadmap

No obligation remains for the displayed rational family at author
standing. A useful ordinary-source language or height bound remains
open; neither L526 nor the integer-conditioned repair is refuted.
