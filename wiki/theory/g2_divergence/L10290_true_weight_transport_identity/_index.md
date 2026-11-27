---
name: theory/g2_divergence/L10290_true_weight_transport_identity
title: "True-weight transported integration by parts"
desc: "An exact native reset identity for the complete original density, with a bounded endpoint and all logarithmic curvature retained."
tags: []
sources: []
id: L10290
statement: |
  Fix odd a>=3, c in {-1,1}, and a positive integer n whose native shortcut
  orbit x_t stays positive. On the normalized two-torus put
  F_j=sum_(t<j)s^t u^(x_t), D_j=sum_(t<j)s^t, Z_j=(F_j,D_j),
  b_j=1+|Z_j|^2, W_j=integral log b_j and w_j=Z_j/b_j.
  Let R(s^t u^x)=s^(t+1)u^(T_(a,c)(x)), P(f,d)=(Rf,sd),
  H_j=integral[r_j-1-log r_j], r_j=b_(j+1)/b_j,
  E_j=2 integral(1/b_j), T_j=2 Re<w_j,(P-I)Z_j>,
  Q_j=2 Re<P* w_j-w_(j-1),Z_j> for j>=1, Q_0=0,
  and B_N=2 Re<w_(N-1),Z_N> for N>=1, B_0=0.
  Then W_N=B_N+sum_(j<N)(T_j+E_j-H_j-Q_j), and
  -sqrt(2)<=B_N<=2+sqrt(2). The complete H_j is retained; the identity
  alone supplies no upper bound on the interior sum.
status: proved
tier: 0
depends_on: [L10289]
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T20:04:18Z
---

# True-weight transported integration by parts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10290_true_weight_transport_identity/_proof|_proof]]: An exact native reset identity for the complete original density, with a bounded endpoint and all logarithmic curvature retained.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is asserted.

Read the [argument](_proof.md) for definitions, quantifiers and limits.

**Dependency role.** [[theory/g2_divergence/L10289_original_density_variation/_index|L10289 identifies the complete curvature whose terms this identity retains]].

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]]
recomputes the stated finite controls with rational coefficients and native
integer orbits. It does not infer an infinite bound from sampled prefixes.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/_index|signed transport sketch]] locates its role and the remaining
quantitative supplier. No result here proves L528 or an ordinary-source
block exclusion.
