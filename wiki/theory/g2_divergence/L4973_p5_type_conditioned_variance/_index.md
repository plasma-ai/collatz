---
name: theory/g2_divergence/L4973_p5_type_conditioned_variance
title: "One variance budget for a full-type past forest"
desc: |
  L4973: Conditioning on complete counts preserves the signed factorization and lowers the total variance budget while changing its marginal.
tags: []
sources: []
id: L4973
statement: |
  In the starred setting of L4971, partition the relevant ordinary pasts
  with current residues8,12 by their full type tau=(n_2,n_3), optionally
  including the last backward letter. For every canonical prefix pi define
  W_(tau,pi,r,d), its row sums n_r, column sums t_d, total T and determinant
  Delta as in L4970. At an unresolved first-crossing level ell use the actual
  four future coefficients, including cells with zero past weight, and put
  R=sum_(tau,pi,r,d)(n_r t_d/T)A_(pi,r,d),
  C=sum_(tau,pi:K_pi=ell)(Delta/T)D_pi,
  V(ell)=sum_(tau,pi:K_pi=ell)Delta^2/(Tt_2t_3),
  Q(ell)=sum_(tau,pi:K_pi=ell)(t_2t_3/T)D_pi^2.
  Then e_b*(27m)=R+C, |C|^2<=VQ, and
  sum_ell V(ell)<=B_typed=sum_tau n_(tau,root,8)n_(tau,root,12)/T_(tau,root)
  <=B_b. The full forest's internal variance sum equals B_typed.
  L4970's entire weighted pair-path inequality holds with these typed R,Q,B
  and their actual changed marginal error. At a fixed prefix, with
  u_tau=n_(tau,8)/T_tau, v_tau=t_(tau,2)/T_tau and aggregate u,v,
  Delta/T=sum_tau Delta_tau/T_tau+sum_tau T_tau(u_tau-u)(v_tau-v).
  Zero denominators use the empty-cell convention. No uniform arithmetic
  estimate on the resulting right side is asserted.
status: proved
tier: 0
depends_on: [L4971, L4969, L4970]
created: 2026-10-27T22:06:32Z
updated: 2026-10-27T22:06:32Z
---

# One variance budget for a full-type past forest

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4973_p5_type_conditioned_variance/_proof|_proof]]: Conditioning on complete counts preserves the signed factorization and lowers the total variance budget while changing its marginal.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

**Dependency roles.** [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 preserves occupancy and supplies the starred ordinary sets]]; [[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|L4969 localizes the mixed difference to exact odd cost]]; [[theory/g2_divergence/L4970_p5_shared_past_variance/_index|L4970 supplies the pure-leaf variance and all weighted cross terms]].



The [proof](_proof.md) supplies the stated result. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The research argument distinguishes its use from the open uniform estimate]].

## Roadmap

The forest identity and conditional inequality are complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|Bound the actual changed marginal and weighted future differences uniformly]].

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/_index|the corpus-local finite evidence]]. Finite checks do not prove an asymptotic count.
