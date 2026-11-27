---
name: theory/g0_cycles/L2514_coupled_denominator_shadows
desc: >-
  L2514: Three actual two-state sources retain full denominator shadows after their maximal exact common polynomial factor is removed.
tags: []
sources: []
id: L2514
statement: >-
  Use L2512 with n=17,m=27,p=3,q=5^t,i=1,j=15,U=(0,0,1)
  and V marked at (0,3),(28,81),(240,313) for t=1,3,4 respectively.
  These primitive normalized literal unit sources have minimum >54,
  g=H(3), v_5(D)=t+1, v_5(g)=0 and 5^(t+1)*g dividing C_2.
  In all three, the monic gcd over Q of P_f and P_h1 is exactly H,
  where h1=sigma(2f); hence their residual polynomials are coprime.
  At t=1, C_pm0=C_2=gcd(D,C_2)=25g<D and min y>80, although
  P_h1(-3)=10 modulo 25; the upper resultant instead has roots
  one and two in common with P_h1 modulo five. No complete C_2
  value is asserted for t=3 or t=4.
status: proved
tier: 0
depends_on: [L2512, L2507]
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# theory/g0_cycles/L2514_coupled_denominator_shadows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2514_coupled_denominator_shadows/_proof|_proof]]: Full argument location, exact scope and author standing for L2514.

***

The [proof](_proof.md) explains the modular nullity certificates and
the exact common-factor check. All arithmetic is reproducible from
the short lane parameters. These witnesses refute exact-content
equality for C_2; they do not refute its proposed strict upper bound.

Dependency roles: [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]]
supplies the literal source and common factor;
[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]]
supplies retention of the entire true divisor g after stabilization.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|exact evidence contract]]
gives the complete command, inputs, arithmetic model and finite scope.

## Roadmap

No gap is claimed in the stated result. The
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|whole-target sketch]]
retains the uniform strict divisor gap and the tested carry construction.
