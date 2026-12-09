---
name: theory/g1_tower/L3297_cofinal_numerator_character
desc: |
  Nonrational reduction modulo three supplies a cofinal integer-escaping numerator, without a height bound.
tags: []
sources: []
id: L3297
statement: |
  Let Phi be an integral formal power series and suppose its reduction modulo 3
  is not rational over F_3(z). Fix a real t with 1<t<2 and put
  L_D=floor(tD)+1. For cofinally many positive integers D the integer
  module Gamma(D,L_D)={(A,B) in Z[z]^2: deg A,deg B<=D,
  B Phi-A=0 mod z^(L_D)} contains a pair with 3 not dividing A_D.
  At these same cuts the L_D-D-1 coefficient constraints on B have
  full row rank modulo 3, and evaluation of Gamma(D,L_D) at any
  nonzero rational point has rank two over Q.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3297_cofinal_numerator_character

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3297_cofinal_numerator_character/_proof|_proof]]: Cofinal formal rank, a two-row polynomial basis, and an exact integral lift of a unit character.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
self-contained. No independent examination, cofinal size estimate, or proof
of L527 is claimed. The conclusion concerns the literal integral coefficient
kernel, without saturating its evaluated image.

For a reset source with $\Phi(2/3)=-3^d M$ in $\mathbb Q_2$, $d\ge1$,
the supplied pair gives a nonzero integer
$3^D A(2/3)+3^{D+d}B(2/3)M$ whenever $M$ is an ordinary integer.
The numerator is a unit modulo three and the slope is divisible by three.
The full prefix substitution preserves this separation, as the
[paid interface](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/interfaces.md)
shows. The theorem gives no bound on gaps between its degree cuts.

Every fixed ramp with unit gaps has nonrational reduction: its nonzero
coefficients are powers of two and its support has arbitrarily long gaps.
For other tapes the reduction hypothesis must be checked; it is not asserted
for arbitrary H1 or for arbitrary orbit-selected windows.

The [research argument](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/_index.md)
states the exact missing short-character bound and the tested integral
updates. [[theory/g1_tower/L3298_bounded_source_height_obstruction/_index|L3298]]
shows that bounded coefficients and nonrational reduction alone cannot
give that bound. Rational cyclic sources fail the reduction hypothesis;
no admissible cyclic root is removed.

## Roadmap

The stated cofinal integer-escaping numerator character is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a quantitative height and degree-gap bound for actual reset sources remains open in the linked integral-sources research argument.
