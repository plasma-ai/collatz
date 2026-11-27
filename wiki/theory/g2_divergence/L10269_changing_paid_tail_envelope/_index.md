---
name: theory/g2_divergence/L10269_changing_paid_tail_envelope
title: Changing paid-tail envelopes and moving signed directions
desc: |
  An all-future changing dual, corrected endpoint relaxation, conditional tail limit and decay of the minimum-height selection rule.
tags: []
sources: []
id: L10269
statement: |
  Let z>=2 be a fixed ordinary shifted source, P_t=(a_t,E_t),
  C_t=E_t/a_t, K_t=a_(t+1)+E_(t+1), W_t=(z+C_t)/(1+C_t).
  Every finite root row supported at or after T satisfies
  abs(F_1(z)) <= (W_T/2) sum K_t abs(c_t) <= (W_T/2) K_U ||c||_1.
  The dual (3/W_T,0,-2/W_T) is feasible for every such future column.
  For a fixed finite positive-depth window containing its earliest rank-three
  bank, the high-precision supremum of
  odd-leading pure-dyadic endpoint certificates is the maximum of
  abs(x_i y_j-x_j y_i)/(K_u(x_i+x_j)) over rank-three prefix endpoints u
  and T<=i<j<=u, where x_t=P_t(z), y_t=P_(t+1)(z).
  If z_t tends to infinity, both all-finite-tail, high-precision certificate
  suprema tend, as positive-depth T tends to infinity, to W_infinity/2,
  with W_infinity=(z+C_infinity)/(1+C_infinity), interpreted as 1 if
  C_infinity is infinite. Independently of divergence, odd targets with
  nu tending to infinity, abs(p+2^nu/z)<=1 and moving T tending to infinity
  have every paid certificate tending to zero, uniformly in the final
  endpoint. These statements do not exclude a further consequence of DIV+H2.
status: proved
tier: 0
depends_on: [L10267, L10268]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:29:51Z
---

# Changing paid-tail envelopes and moving signed directions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10269_changing_paid_tail_envelope/_proof|_proof]]: Complete author proof with original-source accounting and explicit controls.

***

**Standing.** Complete author argument, tier 0. No independent examination or
formal verification is asserted. No divergent positive orbit is excluded.

Read [[theory/g2_divergence/L10269_changing_paid_tail_envelope/_proof|the proof with all normalizations and scope limits]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|finite evidence reconstructs the stated original rows and controls]].

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/_index|signed-price-body sketch separates representation and payment from the open source-dependent cofinal supplier]].

**Dependency roles.** [[theory/g2_divergence/L10267_free_odd_scalar_price_envelope/_index|L10267 supplies the free odd-scalar rational-envelope equivalence]]; [[theory/g2_divergence/L10268_earliest_odd_root_image/_index|L10268 supplies the complete odd-root image and scalar formulas]].

## Roadmap

The local statement is proved at author standing. The linked sketch states
the exact remaining implication toward L528; it is not a consequence of this
claim's finite tests.
