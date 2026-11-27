---
name: theory/spine_potential/paid_excursion/L12969_unbounded_offset_expanding_word
title: "L12969: Unbounded offsets with original exponential growth"
desc: "Unbounded offsets with original exponential growth."
tags: []
sources: []
id: L12969
statement: |
  For the infinite formal binary word formed by concatenating
  1^(2j)0^j for j=1,2,..., set lambda_u=3^o_u/2^u. Every prefix has
  lambda_u^3 >= (9/8)^u, and at U_j=3j(j+1)/2 the coefficient is
  (9/8)^(j(j+1)/2). The canonical even tails
  t_u=lambda_u sum_(v>=u, letter 0)1/lambda_v are finite but unbounded.
  The literal four-step carry generating series is nonrational.
  No ordinary positive integer admission of the infinite word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:04:49Z
---

# L12969: Unbounded offsets with original exponential growth

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12969_unbounded_offset_expanding_word/_proof|_proof]]: Unbounded offsets with original exponential growth.

***

The [complete author argument](_proof.md) is recorded at tier 0. There is no independent review or formal verification.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact original-source evidence]] reconstructs the finite witnesses and controls. It does not establish an open asymptotic bound or confer an independent tier.

## Roadmap

The stated result has a complete author argument. [[research/spine_potential/paid_excursion/offset_admission/_index|The complete offset-admission sketch]] identifies the remaining original-source estimate and its scope.
