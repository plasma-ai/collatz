---
name: theory/g1_tower/L12595_native_determinant_selection
title: "Native determinant selection"
desc: |
  A conic-defect argument turns a nonzero diagonal contact determinant into native source selection without asserting full evaluation rank.
tags: []
sources: []
id: L12595
statement: |
  Let F=sum c_j z^j be a formal power series with integer coefficients, rho=2/3, m>=2 and N=2m-2. Let Lambda_m consist of integral triples with degree caps (m-1,m-2,m-2) and P0+P1F+P2F^2=0 modulo z^N. Put T_m[a,i]=c_(m-1+a-i) for 0<=a,i<m-1. If det T_m!=0, then for every rational C there is A in Lambda_m with A(rho,-C)!=0. For m>=3, the rational point-evaluation image of Lambda_m has rank three exactly when the matrix with rows ((f_(k-i))_(0<=i<m-1)), for f=F,F^2 and m<=k<N, has column rank m-1. Neither conclusion is a price bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:15:00Z
updated: 2026-10-30T12:21:46Z
---

# Native determinant selection

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12595_native_determinant_selection/_proof|_proof]]: A conic-defect argument turns a nonzero diagonal contact determinant into native source selection without asserting full evaluation rank.

***

**Standing.** Author-recorded, tier 0. No independent review or formal warrant is claimed.

[The proof](_proof.md) establishes the stated scope.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/order_bases|The native order-basis argument distinguishes qualitative selection from the full integer price]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared replay retains exact native coefficient arrays, ranks and saturation controls]].

## Roadmap

The stated result is closed at author standing. The cofinal selected-price estimate remains open.
