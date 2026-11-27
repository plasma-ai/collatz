---
name: theory/g1_tower/L833_inverse_weight_height_obstruction
desc: |
  The proposed positive shortcut-inverse transfer operator has no
  superharmonic weight uniformly comparable to a fixed power of
  ordinary height. Both inverse branches remain in the obstruction.
tags: []
sources: []
id: L833
statement: |
  For s>0 and a finite positive function phi on the positive integers,
  define (L_s phi)(z)=2^(-s)phi(2z)
  +1_(z=2 mod3)(3/2)^s phi((2z-1)/3), omitting the second term
  when its guard fails. There are no real t, constants 0<c<=C<infinity,
  and such a phi for which, at every positive integer z,
  c(z+1)^t<=phi(z)<=C(z+1)^t and L_s phi(z)<=phi(z).
  This concerns exactly the stated operator and two-sided uniform
  height comparison. [map: positive inverse branches of shortcut T]
status: proved
tier: 0
lean: Collatz.L833.claim
depends_on: []
created: 2026-10-21T17:40:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L833_inverse_weight_height_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L833_inverse_weight_height_obstruction/_proof|_proof]]: Even and odd inverse chains force the height exponent to equal the
operator parameter; the remaining positive branch then accumulates
a uniform cost along arbitrarily long guarded integer chains.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/spine_lifting/inverse_weights|inverse-tree potential test]]
seeks an arithmetic replacement for a bounded inverse-word allowance.
This result rejects every weight with a uniform fixed-power comparison
to ordinary height for its proposed operator. It does not exclude a
different operator or a weight with essential arithmetic fluctuations.

## Proof

The
[[theory/g1_tower/L833_inverse_weight_height_obstruction/_proof|proof compares the even chain and an integral odd inverse chain, then retains both terms at the forced exponent]].
The argument uses no external spectral or probabilistic theorem.

## How to verify

Check the two finite-chain inequalities and the exact normalization in
the linked proof. The contradiction holds for arbitrarily long actual
integer chains. No numerical calculation or infinite computation is
needed.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in the
`lean:` field, `Collatz.L833.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
verification is asserted, so the tier stays as recorded.

## Roadmap

The stated obstruction is proved. An alternative potential still needs
both an original-height estimate and an implication to a smaller
predecessor on the complete natural H1 future.
