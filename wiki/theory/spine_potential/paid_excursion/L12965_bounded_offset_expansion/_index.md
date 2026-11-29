---
name: theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion
title: "L12965: Bounded offsets and uniform coefficient expansion"
desc: "Bounded offsets and uniform coefficient expansion."
tags: []
sources: []
id: L12965
statement: |
  For a finite binary path with lambda_0=1, lambda'=3lambda/2 or
  lambda/2, and positive offsets t'=3t/2 or (t-1)/2 respectively,
  lambda_(u+k)/lambda_u equals
  (t_(u+k)+3/4)/(t_u+3/4) times the product, for u<=v<u+k,
  of (t_v+3/4)/(t_v+1/2). If all these offsets are at most T, this
  ratio is at least [(3/4)/(T+3/4)] [1+1/(4T+2)]^k.
  For an infinite word with canonical finite even tails
  t_u=lambda_u sum_(v>=u, letter 0)1/lambda_v>0, bounded t_u are
  equivalent to the existence of C>0,rho>1 with
  lambda_(u+k)/lambda_u>=C rho^k for all u,k>=0.
status: proved
tier: 0
lean: Collatz.L12965.claim
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# L12965: Bounded offsets and uniform coefficient expansion

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion/_proof|_proof]]: Bounded offsets and uniform coefficient expansion.

***

The [complete author argument](_proof.md) is recorded at tier 0. The
declaration named in the `lean:` field, `Collatz.L12965.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and the tier
stays as recorded. There is no independent review.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact original-source evidence]] reconstructs the finite witnesses and controls. It does not establish an open asymptotic bound or confer an independent tier.

## Roadmap

The stated result has a complete author argument. [[research/spine_potential/paid_excursion/offset_admission/_index|The complete offset-admission sketch]] identifies the remaining original-source estimate and its scope.
