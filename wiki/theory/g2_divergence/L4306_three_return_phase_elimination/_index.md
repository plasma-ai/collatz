---
name: theory/g2_divergence/L4306_three_return_phase_elimination
title: Phase elimination and exact rank for three returns of one integer
desc: |
  Endpoint congruence gives an exact lattice enlargement of index q gcd(q,a), while the determinant splits into evaluation and zero-direction scales.
tags: []
sources: []
id: L4306
statement: |
  On one positive integer shifted shortcut 3x+1 orbit z_i=P_i z_0+R_i,
  let 0<=t<s<u, delta_s=z_s-z_t!=0, v=v2(delta_s), and u>s+v.
  Set X=2^u(P_s-P_t,R_s-R_t), Y=2^u(P_u-P_t,R_u-R_t),
  a=gcd(X_A,Y_A), and choose alpha*X_A+beta*Y_A=a.
  Put U=alpha*X+beta*Y and V=-(Y_A/a)*X+(X_A/a)*Y.
  For every positive odd q with z_t=z_s=z_u mod q, put d=gcd(a,q).
  Then {W/q:W in ZX+ZY and W in qZ^2}=Z(U/d)+Z(V/q).
  Its index over ZX+ZY is q*d, and both determinants have exact
  two-adic valuation u+v. No multiplier-phase congruence is needed.
  If the endpoints also agree mod 2^j for an integer j>=0, its evaluations at z_0 lie in
  2^(u+j)Z. For any integral basis B_1,B_2, if
  e=gcd(abs(B_1(z_0))/2^u,abs(B_2(z_0))/2^u), its zero-evaluation
  kernel is m Z(1,-z_0), where abs(det L)=2^u*e*m.
  The complete odd saturation is the congruence lattice A*nu+B=0
  mod 2^(u+v), nu=-Y_B/Y_A mod 2^(u+v). Writing v_u=v2(z_u-z_t),
  with v_u=infinity for equality, its evaluation ideal is
  2^(u+min(v,v_u)) Z and its zero-direction multiplier is
  2^max(0,v-v_u). In particular, with t,s,z_0 fixed and u growing,
  every Euclidean or l1 shortest vector of the complete odd saturation is eventually
  a zero evaluation. No bound on the shortest nonzero evaluation
  is asserted from H2, rank or determinant alone.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T15:10:20Z
---

# Phase elimination and exact rank for three returns of one integer

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4306_three_return_phase_elimination/_proof|_proof]]: Complete author argument for L4306, with its scope and controls.

***

**Standing.** Complete author-recorded argument, tier 0. No independent
whole-statement review or Lean warrant is retained. This does not prove L528.

This removes the multiplier phase from qualitative recurrence and computes the full index. The kernel split identifies the remaining nonzero-height obligation.

The [proof](_proof.md) states the conventions and all deductions.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared finite evidence]] checks
the declared exact fixtures and controls. The infinite conclusion rests on
the written argument, not on an extrapolation from those checks.

## Roadmap

The stated proposition is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The whole-target sketch]] retains the unresolved
same-integer occurrence and nonzero-height obligation.
