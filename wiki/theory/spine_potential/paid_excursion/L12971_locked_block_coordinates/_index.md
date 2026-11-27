---
name: theory/spine_potential/paid_excursion/L12971_locked_block_coordinates
title: "L12971: Exact locked block coordinates"
desc: "Exact locked block coordinates."
tags: []
sources: []
id: L12971
statement: |
  For the shortcut map T(x)=(3x+1)/2 on odd x and x/2 on even x, put
  x_u=T^u(m) for a positive integer m and lambda_u=3^o_u/2^u, where o_u
  counts odd states before time u. Suppose a real Gamma gives strict offsets
  0<t_u=Gamma*lambda_u-x_u-1<3/2 through a finite record, consider consecutive
  complete blocks after even steps, of k_j odd steps followed by one even step.
  Put W_j=x_(s_j)+1, V_j=W_j/2^k_j, delta_j=t_(s_j)/2^k_j, and
   a_j=3^k_j*delta_j-1. Then k_j>=4, V_j is positive odd, 0<a_j<1/2,
  V_(j+1)=(3^k_j*V_j+1)/2^(k_(j+1)+1), and
   delta_(j+1)=(3^k_j*delta_j-1)/2^(k_(j+1)+1).
  With K_j=sum_(i<j)k_i and D_j=sum_(i<j)(k_(i+1)+1), an integer C_j satisfies
  2^D_j*V_j=3^K_j*V_0+C_j and
  C_j=3^K_j*delta_0-2^D_j*delta_j. Moreover D_j=s_j-s_0+k_j-k_0.
  The interval for C_j obtained from 3^k_j*delta_j in (1,3/2) has length
  2^(D_j-1)/3^k_j, less than its congruence spacing 2^D_j.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:40:00Z
---

# L12971: Exact locked block coordinates

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_proof|_proof]]: Exact locked block coordinates.

***

The [complete author argument](_proof.md) supports the stated tier 0
standing. There is no independent review or formal verification.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact offset-admission evidence]]
reconstructs the finite witnesses and controls. It awards no independent tier.

## Roadmap

The stated result is closed at author standing. The
[[research/spine_potential/paid_excursion/offset_admission/block_payment|block-payment argument]] retains its scope and
[[research/spine_potential/paid_excursion/offset_admission/_index|the whole-target sketch]] identifies the unpaid source bound.
