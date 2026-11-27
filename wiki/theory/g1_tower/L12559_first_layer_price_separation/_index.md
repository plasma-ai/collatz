---
name: theory/g1_tower/L12559_first_layer_price_separation
title: The first binary layer can be exponentially more expensive
desc: |
  An exact family separates the first nonzero binary source class from unrestricted source escape in the whole normal quadratic lattice.
tags: []
sources: []
id: L12559
statement: |
  For m>=2 and ceil(m/2)<=a<=m-1, let F be an integer formal series and a complete literal
  source whose first nonzero deposit is at a, so that its coefficient there
  is odd and all later coefficients are even. Put rho=2/3, N=2m-2,
  I(A)=3^(m-1)A(rho,F(rho)) in Z_2, and let Lambda_m consist of integral
  quadratics A=P0+P1 X+P2 X^2 with deg P0<=m-1, deg P1,P2<=m-2 and
  A(z,F)=O(z^N). For the full weighted coefficient l1 norm, the minimum
  nonzero image valuation is N. The minimum norm in the first class
  I(A)/2^N=1 modulo 2 is rho^(N-2a), whereas the minimum norm among
  I(A)!=0 is rho^(m-2). Their ratio is (3/2)^(2a-m). This is a family
  statement, not a cofinal assertion with changing initial gaps on one source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# The first binary layer can be exponentially more expensive

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12559_first_layer_price_separation/_proof|_proof]]: An exact family separates the first nonzero binary source class from unrestricted source escape in the whole normal quadratic lattice.

***

The [proof](_proof.md) gives the conventions, complete argument and scope.
This result is used in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/selected_regeneration|the selected-class regeneration sketch]].

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. The cofinal selected-price supplier and L527 remain open.

**How to verify.** Read the statement and [proof](_proof.md).

## Roadmap

The stated result is established at author standing. It supplies no cofinal
price bound on one actual positive integer H1 source.
