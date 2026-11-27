---
name: theory/g0_cycles/L2520_uniform_two_state_five_power_shadows
desc: >-
  L2520: Every level of an explicit literal two-mark family retains a full false five power in both separate-state certificates.
tags: []
sources: []
id: L2520
statement: >-
  For every t>=1 let ell=13*5^t and form the (17,27) binary lane
  source with U=(0,0,1), second period ell and two marks defined by
  the principal-unit logarithm and modulo-four equations below.
  This source is primitive and minimum-discrepancy normalized,
  has K=51ell, E=81ell and minimum value greater than 54. With
  D=2^E-3^K, g=gcd(D,P_f(3)) and the actual certificates C_pm0,C_2
  of L2507, v_5(D)=t+1, v_5(g)=0, and 5^(t+1)*g divides both
  gcd(D,C_pm0) and gcd(D,C_2). At the entry root -3 the actual
  second-state polynomial has valuation exactly one.
status: proved
tier: 0
depends_on: [L2507, L2512, L2519]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2520_uniform_two_state_five_power_shadows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2520_uniform_two_state_five_power_shadows/_proof|_proof]]: Full argument location and exact author scope for L2520.

***

The complete mark equations and their unique digit lifts are in the
linked proof. Writing A=3^17, B=2^27, M=5^(t+1), let u=B/A modulo M
and iota^2=-1 with iota=2 modulo five. The targets eta_0,eta_1 from
the explicit residual polynomials give
U-V=eta_0 and U+iota^(-3)V=eta_1. Both U,V are principal units.
Choose u^a=U, u^b=V and a=0, b=3 modulo four, with
0<=a,b<4*5^t<ell. The first marks are (16,19), (56,39), (356,339).

L2512 supplies the exact common factor; L2519 supplies the actual
successor carry, and L2507 retains the full true content. This proves
unbounded capped surplus, not failure of a strict bound below D.

The [proof](_proof.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]] retains the full true divisor in both certificates; [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]] supplies the exact common cyclic factor; [[theory/g0_cycles/L2519_uniform_binary_lane_carries/_index|L2519]] fixes the actual second state.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated result. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
